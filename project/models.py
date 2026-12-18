"""this file is the only place that talks to the MySQL database

views.py asks for something, like "get item 6", a function here gets or saves it
in the database and sends the answer back to show on the page
the database login is set in project/__init__.py
"""
# libraries are ready-made code we borrow so we don't write everything ourselves
from datetime import datetime  # gets the current date and time

# werkzeug scrambles passwords and checks a typed password against the scrambled one
from werkzeug.security import check_password_hash, generate_password_hash

from project import mysql  # the connection to the database, set up in project/__init__.py

ACCESS_LEVELS = ['Public', 'Restricted', 'Private']  # what a review decision can set, new items start as 'Under review'


def _run(sql, params=(), fetch='all'):
    """sends one instruction to the database and gives back the answer
    every function below uses this, typed values are kept separate from the instruction,
    so nothing a user types can change what it does
        """
    cursor = mysql.connection.cursor()  # each row comes back labelled by column name
    try:
        cursor.execute(sql, params)
        if fetch == 'all':
            return list(cursor.fetchall())
        if fetch == 'one':
            return cursor.fetchone()
        mysql.connection.commit()                      # saves the change
        return cursor.lastrowid
    finally:
        cursor.close()


def _day(value):
    # shows a date as plain text like 2026-12-16
    return value.strftime('%Y-%m-%d') if value else ''


# these get the lists for the dropdown boxes
def get_roles():
    return [r['role_name'] for r in _run('SELECT role_name FROM user_roles ORDER BY role_id')]


def get_item_types():
    return [r['type_name'] for r in _run('SELECT type_name FROM item_type ORDER BY item_type_id')]


def get_communities():
    return [r['com_name'] for r in _run('SELECT com_name FROM community ORDER BY community_id')]


def get_protocols():
    # gets the protocol names for the tick boxes
    return [(r['protocol_id'], r['cul_name']) for r in _run('SELECT protocol_id, cul_name FROM cultural_protocol ORDER BY protocol_id')]


def protocol_names(ids):
    # turns the ticked protocol numbers back into names
    wanted = [int(i) for i in ids if str(i).isdigit()]
    return [name for pid, name in get_protocols() if pid in wanted]


# these get, save and delete items
# review_status is worked out: Under review, Reviewed (a decision with a reason is recorded) or Not reviewed
ITEM_COLUMNS = ('item_id, title, author, publish_date, item_description, sensitivity_note, '
                'type_name, com_name, language_group, image_file, access_level, '
                "CASE WHEN access_level = 'Under review' THEN 'Under review' "
                'WHEN EXISTS (SELECT 1 FROM assessment a WHERE a.item_id = items.item_id AND a.decision_reason IS NOT NULL) '
                "THEN 'Reviewed' ELSE 'Not reviewed' END AS review_status")


def visible_levels(role):
    """says which items each type of user is allowed to see
    not logged in: Public only, Public user: Public and Restricted, Staff, Elder, Admin: everything
    (items still Under review are only shown to Staff, Elders and Admin)
        """
    if role in ('Library Staff', 'Community Reviewer/Elder', 'Admin'):
        return ('Public', 'Restricted', 'Private', 'Under review')
    if role == 'Public':
        return ('Public', 'Restricted')
    return ('Public',)


def _attach_protocols(items):
    # adds each item's protocols to it (they are kept in a separate table)
    if not items:
        return items
    marks = ', '.join(['%s'] * len(items))
    rows = _run('SELECT ip.item_id, cp.cul_name FROM item_protocol ip JOIN cultural_protocol cp ON cp.protocol_id = ip.protocol_id '
                f'WHERE ip.item_id IN ({marks}) ORDER BY cp.protocol_id', [i['item_id'] for i in items])
    for item in items:
        item['protocols'] = [r['cul_name'] for r in rows if r['item_id'] == item['item_id']]
        item['publish_date'] = _day(item['publish_date'])
    return items


def get_items(role, search='', type_name=''):
    # gets the items this user may see, then narrows them by the type button and the search words if used
    levels = visible_levels(role)
    sql = f'SELECT {ITEM_COLUMNS} FROM items WHERE access_level IN ({", ".join(["%s"] * len(levels))})'
    params = list(levels)
    if type_name:
        sql += ' AND type_name = %s'
        params.append(type_name)
    if search.strip():
        sql += ' AND (title LIKE %s OR author LIKE %s OR item_description LIKE %s)'
        params += ['%' + search.strip() + '%'] * 3
    return _attach_protocols(_run(sql + ' ORDER BY item_id', params))


def get_item(item_id):
    # gets one item by its number, or nothing if it doesn't exist
    row = _run(f'SELECT {ITEM_COLUMNS} FROM items WHERE item_id = %s', (item_id,), 'one')
    return _attach_protocols([row])[0] if row else None


def _set_item_protocols(item_id, protocol_ids):
    # saves which protocols were ticked: clears the old ones, then adds the new ones
    _run('DELETE FROM item_protocol WHERE item_id = %s', (item_id,), None)
    for pid in sorted({int(p) for p in protocol_ids if str(p).isdigit()}):
        _run('INSERT INTO item_protocol (item_id, protocol_id) VALUES (%s, %s)', (item_id, pid), None)


def save_item(data, protocol_ids, item_id=None):
    # saves an item: adds a new one if there is no item number, otherwise updates that item
    # the access level is never set here: new items start 'Under review' and only a review decision changes it
    values = [data.get(f, '').strip() for f in ('title', 'author', 'item_description', 'sensitivity_note', 'type_name',
                                                'com_name', 'language_group', 'image_file')]
    publish_date = data.get('publish_date', '').strip() or None
    if item_id is None:
        item_id = _run('INSERT INTO items (title, author, item_description, sensitivity_note, type_name, com_name, '
                       'language_group, image_file, publish_date, access_level, community_id) '
                       "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 'Under review', "
                       '(SELECT community_id FROM community WHERE com_name = %s))', values + [publish_date, values[5]], None)
    else:
        _run('UPDATE items SET title=%s, author=%s, item_description=%s, sensitivity_note=%s, type_name=%s, com_name=%s, '
             'language_group=%s, image_file=%s, publish_date=%s, community_id=(SELECT community_id FROM community WHERE com_name = %s) '
             'WHERE item_id=%s', values + [publish_date, values[5], item_id], None)
    _run('DELETE FROM item_community WHERE item_id = %s', (item_id,), None)
    _run('INSERT INTO item_community (item_id, community_id) SELECT item_id, community_id FROM items '
         'WHERE item_id = %s AND community_id IS NOT NULL', (item_id,), None)
    _set_item_protocols(item_id, protocol_ids)
    return get_item(item_id)


def delete_item(item_id):
    # deletes an item, after first deleting the comments, requests and protocols that belong to it
    for table in ('comments', 'assessment_participant'):
        _run(f'DELETE FROM {table} WHERE assessment_id IN (SELECT assessment_id FROM assessment WHERE item_id = %s)', (item_id,), None)
    for table in ('assessment', 'view_request', 'item_protocol', 'item_community'):
        _run(f'DELETE FROM {table} WHERE item_id = %s', (item_id,), None)
    _run('DELETE FROM items WHERE item_id = %s', (item_id,), None)


# these get users, check logins and create accounts
def _user(row):
    # turns the database's 0/1 for active into yes/no
    if row:
        row['isActive'] = bool(row['isActive'])
    return row


USER_COLUMNS = 'user_id, username, email, role_name, isActive, password_hash'


def get_user(user_id):
    # gets one user by their number
    return _user(_run(f'SELECT {USER_COLUMNS} FROM users WHERE user_id = %s', (user_id,), 'one'))


def get_users():
    # gets all users, for the Admin users page
    return [_user(r) for r in _run(f'SELECT {USER_COLUMNS} FROM users ORDER BY user_id')]


def find_user_by_email(email):
    # finds a user by their email address
    return _user(_run(f'SELECT {USER_COLUMNS} FROM users WHERE LOWER(email) = LOWER(%s)', (email.strip(),), 'one'))


def check_login(email, password):
    """checks a login, finds the user by email, then checks the password they typed
    the database never stores real passwords, only a scrambled version, so the typed password
    is scrambled the same way and the two are compared, if anything is wrong (no such email,
    account switched off, wrong password) it gives the same answer, so nobody can use the
    login page to find out which emails exist
        """
    user = find_user_by_email(email)
    if user and user['isActive'] and check_password_hash(user['password_hash'], password):
        return user
    return None


def create_user(username, email, password):
    # creates a new account, the password is saved scrambled, and the role is always Public so nobody can sign up as an Admin
    user_id = _run('INSERT INTO users (username, password_hash, email, role_name, role_id, isActive) '
                   "VALUES (%s, %s, %s, 'Public', (SELECT role_id FROM user_roles WHERE role_name = 'Public'), 1)",
                   (username.strip(), generate_password_hash(password), email.strip()), None)
    return get_user(user_id)


def update_user(user_id, role_name, is_active):
    # changes a user's role and whether they can log in
    if role_name in get_roles():
        _run('UPDATE users SET role_name = %s, role_id = (SELECT role_id FROM user_roles WHERE role_name = %s), isActive = %s '
             'WHERE user_id = %s', (role_name, role_name, 1 if is_active else 0, user_id), None)
    return get_user(user_id)


# these handle requests to view Restricted items
# gets each request with who asked, the item's title, and who decided it (blank until someone decides)
REQUEST_SQL = ('SELECT r.request_id, r.item_id, r.user_id, r.purpose, r.visit_date, r.view_status, r.submitted_at, '
               'r.decision_note, u.username, u.email, i.title, d.username AS decided_by '
               'FROM view_request r JOIN users u ON u.user_id = r.user_id JOIN items i ON i.item_id = r.item_id '
               'LEFT JOIN users d ON d.user_id = r.decided_by_user_id')


def _request(row):
    # shows the dates as plain text
    row['visit_date'] = _day(row['visit_date'])
    row['submitted_at'] = _day(row['submitted_at'])
    return row


def get_requests():
    # gets every request to view an item, for the Staff requests page
    # each one comes with who asked, the item title, the visit date, the reason, the status and who decided it
    return [_request(r) for r in _run(REQUEST_SQL + ' ORDER BY r.request_id')]


def get_requests_for_user(user_id):
    # same as get_requests but only for one user, for the My requests page
    return [_request(r) for r in _run(REQUEST_SQL + ' WHERE r.user_id = %s ORDER BY r.request_id', (user_id,))]


def get_user_request(user_id, item_id):
    # gets this user's request for this one item, or nothing if they haven't asked yet
    # the item page uses it to show their status instead of the request form
    if user_id is None:
        return None
    row = _run(REQUEST_SQL + ' WHERE r.user_id = %s AND r.item_id = %s', (user_id, item_id), 'one')
    return _request(row) if row else None


def add_request(item_id, user_id, purpose, visit_date):
    # saves a new request, starting as Pending
    return _run('INSERT INTO view_request (item_id, user_id, purpose, visit_date, view_status, submitted_at) '
                "VALUES (%s, %s, %s, %s, 'Pending', NOW())", (item_id, user_id, purpose.strip(), visit_date), None)


def decide_request(request_id, status, note, decided_by_user_id):
    """approves or rejects a request, this only works while it is still Pending,
    so a request can't be decided twice"""
    cursor = mysql.connection.cursor()
    try:
        cursor.execute('UPDATE view_request SET view_status=%s, decision_note=%s, decided_by_user_id=%s, decided_at=NOW() '
                       "WHERE request_id=%s AND view_status='Pending'", (status, note.strip(), decided_by_user_id, request_id))
        mysql.connection.commit()
        return True if cursor.rowcount else None       # nothing changed means it was already decided
    finally:
        cursor.close()


# these handle comments and the Elder's final decision
def _assessment_id(item_id):
    # each item has one assessment record that its comments belong to, this makes it the first time it's needed
    row = _run('SELECT assessment_id FROM assessment WHERE item_id = %s', (item_id,), 'one')
    return row['assessment_id'] if row else _run('INSERT INTO assessment (item_id) VALUES (%s)', (item_id,), None)


def get_comments(item_id):
    # gets the comments on an item, with who wrote each one
    rows = _run('SELECT u.username, u.role_name, c.posted_at, c.comm_text FROM comments c '
                'JOIN assessment a ON a.assessment_id = c.assessment_id JOIN users u ON u.user_id = c.user_id '
                'WHERE a.item_id = %s ORDER BY c.posted_at, c.comment_id', (item_id,))
    short = {'Community Reviewer/Elder': 'Elder', 'Library Staff': 'Staff'}
    return [{'username': r['username'], 'role_name': short.get(r['role_name'], r['role_name']),
             'posted_at': r['posted_at'].strftime('%Y-%m-%d %H:%M') if r['posted_at'] else '', 'comm_text': r['comm_text']}
            for r in rows]


def add_comment(item_id, user, text):
    # saves a new comment with who wrote it and when
    _run('INSERT INTO comments (assessment_id, user_id, comm_text, posted_at) VALUES (%s, %s, %s, %s)',
         (_assessment_id(item_id), user['user_id'], text.strip(), datetime.now().strftime('%Y-%m-%d %H:%M:%S')), None)


def record_decision(item_id, access_level, reason, protocol_ids, decided_by_user_id):
    # saves the Elder's final decision: the item's new access level, the reason, and the protocols ticked
    assessment_id = _assessment_id(item_id)
    _run('UPDATE items SET access_level = %s WHERE item_id = %s', (access_level, item_id), None)
    _run('UPDATE assessment SET access_level = %s, decision_reason = %s WHERE assessment_id = %s',
         (access_level, reason.strip(), assessment_id), None)
    # remembers who took part in this assessment
    _run('INSERT IGNORE INTO assessment_participant (assessment_id, user_id) VALUES (%s, %s)',
         (assessment_id, decided_by_user_id), None)
    _set_item_protocols(item_id, protocol_ids)
    # also writes the decision as a comment so the page shows who decided it and when
    _run('INSERT INTO comments (assessment_id, user_id, comm_text, posted_at) VALUES (%s, %s, %s, NOW())',
         (assessment_id, decided_by_user_id, 'Decision: ' + access_level + '. ' + reason.strip()), None)
