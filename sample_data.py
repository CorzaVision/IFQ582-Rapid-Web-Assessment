# TEMPORARY sample data so the pages work before the database is connected.
# The back end replaces get_items() and get_item() with real MySQL queries,
# then this whole file is deleted. Field names match the columns in SilverpineLib_v01.sql.

NOTE_DECEASED = ("Aboriginal and Torres Strait Islander users are advised that this item may contain "
                 "images, names, voices or references to people who have passed away.")
NOTE_RESTRICTED = ("This item may contain culturally restricted knowledge. Access is subject to "
                   "consultation with, and approval from, the appropriate cultural representatives.")
NOTE_GENERAL = ("Item contains Aboriginal and/or Torres Strait Islander cultural material. Please approach "
                "this content with respect for the cultural values and protocols of the represented communities.")


# DATABASE: one row of the items table. 'protocols' comes from item_protocol joined to cultural_protocol.
def _item(item_id, title, author, publish_date, description, note, type_name, com_name,
          language_group, access_level, review_status, protocols=()):
    return {
        'item_id': item_id, 'title': title, 'author': author, 'publish_date': publish_date,
        'item_description': description, 'sensitivity_note': note, 'type_name': type_name,
        'com_name': com_name, 'language_group': language_group, 'access_level': access_level,
        'review_status': review_status, 'protocols': list(protocols),
    }


# DATABASE: stand-in for the items table (16 rows, access_level and review_status filled in because the SQL has them blank).
ITEMS = [
    _item(1, 'Indigenous Lands', 'Bevan White', '2026-04-12', 'Publication detailing historical indigenous lands across the Australian continent.', NOTE_GENERAL, 'Book', 'Wurundjeri', 'Woiwurrung', 'Public', 'Reviewed'),
    _item(2, 'Artists of Arnhem Land', 'Kim White', '2022-10-23', 'Article profiling emerging artists from Arnhem Land.', NOTE_DECEASED, 'Article', 'Noongar', 'Noongar (Nyungar)', 'Public', 'Reviewed'),
    _item(3, 'My Land', 'Larissa Neerven', '1975-04-12', 'Short film depicting the changing face of Tennant Creek.', NOTE_DECEASED, 'Video', 'Arrernte', 'Central Arrernte, Eastern Arrernte', 'Private', 'Under review', ['Images of deceased persons']),
    _item(4, 'Katherine Gorge - a history', 'Amber Kway', '1999-10-06', "Publication detailing the historical use of Katherine Gorge from the 1900's to 2020.", 'This item contains historical descriptions or perspectives that may be considered outdated or offensive today.', 'Book', 'Pitjantjatjara', 'Pitjantjatjara', 'Public', 'Reviewed'),
    _item(5, 'Track to Cape York', 'Jared Thomas', '2019-08-04', 'Short film covering an overland trek from Darwin to Cape York.', NOTE_DECEASED, 'Video', 'Kaurna', 'Kaurna', 'Public', 'Reviewed'),
    _item(6, 'Languages of Katherine', 'Kirlie Saunders', '2025-08-04', 'Publication detailing the past and present indigenous languages of Katherine.', NOTE_RESTRICTED, 'Book', 'Wiradjuri', 'Wiradjuri', 'Restricted', 'Reviewed', ['Elder approval required', 'Community consultation']),
    _item(7, 'Songs of Dreamtime', 'Jessica Mauboy', '2023-07-17', 'Recording of traditional songs.', NOTE_DECEASED, 'Audio', 'Gamilaraay', 'Gamilaraay (Kamilaroi)', 'Public', 'Reviewed'),
    _item(8, 'Rivers', 'Emily Kame', '2022-01-02', 'Contemporary painting of rivers from East Arnhem Land.', 'This artwork may contain culturally restricted ceremonial information.', 'Artwork', 'Tiwi', 'Tiwi', 'Restricted', 'Reviewed', ['Restricted gender knowledge']),
    _item(9, 'My Mob', 'Mawalan Bell', '2021-02-03', "Charcoal drawing of the artist's family.", 'This artwork may contain culturally restricted ceremonial information.', 'Artwork', 'Meriam', 'Meriam Mir', 'Restricted', 'Pending', ['Family permission']),
    _item(10, 'Stormbird', "Gondwana Indigenous Children's Choir", '2020-10-23', 'Recording of a Yidinji song.', NOTE_GENERAL, 'Audio', 'Meriam', 'Meriam Mir', 'Public', 'Reviewed'),
    _item(11, 'Dark Emu', 'Bruce Pascoe', '2006-05-20', 'Examines historical accounts of Aboriginal land management, agriculture and food production.', NOTE_RESTRICTED, 'Language preservation material', 'Gamilaraay', 'Gamilaraay (Kamilaroi)', 'Restricted', 'Reviewed', ['Community consultation', 'Educational use only']),
    _item(12, 'The Yield', 'Tara June Winch', '2015-04-01', "A Wiradjuri family's story of returning to Country and preserving ancestral language.", NOTE_RESTRICTED, 'Manuscript', 'Tiwi', 'Tiwi', 'Restricted', 'Under review', ['Elder approval required']),
    _item(13, 'Elder Voices', 'Alexis Wright', '2005-08-12', 'Historical recollections and personal reflections on changing periods across Indigenous Australia.', 'This item contains references to historical events that may cause distress, including colonisation and the experiences of the Stolen Generations.', 'Language preservation material', 'Pitjantjatjara', 'Pitjantjatjara', 'Public', 'Reviewed'),
    _item(14, 'We Come with This Place', 'Debra Dank', '2018-02-03', 'A personal account of Gudanji Country, family relationships and cultural knowledge.', NOTE_DECEASED, 'Book', 'Kaurna', 'Kaurna', 'Public', 'Reviewed'),
    _item(15, 'Too Much Lip', 'Melissa Lucashenko', '2004-03-23', "A story about Kerry Salter's return to her hometown and the fight to protect ancestral land.", 'Reproduction, distribution or reuse may require appropriate cultural permissions.', 'Photo', 'Wiradjuri', 'Woiwurrung', 'Restricted', 'Reviewed', ['No reproduction']),
    _item(16, 'Learning language from our Elders', 'Kirli Saunders', '2019-01-19', 'Language history as told by Indigenous Australian community leaders.', NOTE_DECEASED, 'Language preservation material', 'Noongar', 'Noongar (Nyungar)', 'Public', 'Reviewed'),
]


# BACK END rule: which access levels each role may see. Guest = Public only; Public user = Public + Restricted;
# Staff, Elder and Admin = everything. With MySQL this becomes a WHERE access_level IN (...) clause.
def visible_levels(role):
    """Which access levels a role may see (the team's permission table)."""
    if role in ('Library Staff', 'Community Reviewer/Elder', 'Admin'):
        return ('Public', 'Restricted', 'Private')
    if role == 'Public':
        return ('Public', 'Restricted')
    return ('Public',)


# DATABASE: SELECT from items WHERE access_level allowed, AND type = ?, AND title/author/description LIKE ?
def get_items(role, search='', type_name=''):
    search = search.strip().lower()
    result = []
    for item in ITEMS:
        if item['access_level'] not in visible_levels(role):
            continue
        if type_name and item['type_name'] != type_name:
            continue
        if search and search not in (item['title'] + ' ' + item['author'] + ' ' + item['item_description']).lower():
            continue
        result.append(item)
    return result


# DATABASE: SELECT * FROM items WHERE item_id = ?
def get_item(item_id):
    for item in ITEMS:
        if item['item_id'] == item_id:
            return item
    return None


# ---- users, protocols, access requests and comments (all TEMPORARY sample rows) ----

# DATABASE: user_roles table
ROLES = ['Admin', 'Public', 'Community Reviewer/Elder', 'Library Staff']

# DATABASE: users table (the real table has password_hash; here every user gets the demo hash below).
USERS = [
    {'user_id': 1, 'username': 'James Smith', 'email': 'jsmith@gmail.com', 'role_name': 'Admin', 'isActive': True},
    {'user_id': 2, 'username': 'Sarah Black', 'email': 'sarah.black@bigpond.com', 'role_name': 'Public', 'isActive': True},
    {'user_id': 3, 'username': 'Clay Thompson', 'email': 'Cthom@icloud.com', 'role_name': 'Community Reviewer/Elder', 'isActive': True},
    {'user_id': 4, 'username': 'Jerry Roberts', 'email': 'Robertj@optus.com.au', 'role_name': 'Library Staff', 'isActive': True},
    {'user_id': 5, 'username': 'Peta Jackson', 'email': 'Jacko@reece.com.au', 'role_name': 'Public', 'isActive': True},
    {'user_id': 6, 'username': 'Carly Simon', 'email': 'Carly333@icloud.com', 'role_name': 'Library Staff', 'isActive': True},
    {'user_id': 7, 'username': 'Olivia Parker', 'email': 'Parkes@telstra.com.au', 'role_name': 'Community Reviewer/Elder', 'isActive': True},
]

# DATABASE: cultural_protocol table (empty in Kelleigh's SQL; the ten protocols come from our Assignment 1 design).
PROTOCOLS = [
    (1, 'Images of deceased persons'), (2, 'Restricted gender knowledge'), (3, 'Elder approval required'),
    (4, 'Community consultation'), (5, 'Names withheld'), (6, 'Sensitive location details'),
    (7, 'Seasonal restriction'), (8, 'No reproduction'), (9, 'Family permission'), (10, 'Educational use only'),
]

# DATABASE: view_request table (the extra fields decided_by and decision_note are not columns yet).
VIEW_REQUESTS = [
    {'request_id': 1, 'item_id': 6, 'user_id': 2, 'purpose': 'Research for a community language project.',
     'visit_date': '2026-12-20', 'view_status': 'Pending', 'submitted_at': '2026-12-14'},
    {'request_id': 2, 'item_id': 11, 'user_id': 5, 'purpose': 'Reading for a university essay.',
     'visit_date': '2026-12-18', 'view_status': 'Approved', 'submitted_at': '2026-12-12', 'decided_by': 'Jerry Roberts'},
    {'request_id': 3, 'item_id': 15, 'user_id': 2, 'purpose': 'Personal interest.',
     'visit_date': '2026-12-19', 'view_status': 'Rejected', 'submitted_at': '2026-12-10', 'decided_by': 'Carly Simon'},
    {'request_id': 4, 'item_id': 8, 'user_id': 5, 'purpose': 'Art history assignment.',
     'visit_date': '2026-12-22', 'view_status': 'Pending', 'submitted_at': '2026-12-15'},
]

# DATABASE: comments table (keyed by item here; the real table links through assessment_id).
COMMENTS = {
    6: [{'username': 'Clay Thompson', 'role_name': 'Elder', 'posted_at': '2026-12-10 16:00', 'comm_text': 'Awaiting community consultation.'},
        {'username': 'Jerry Roberts', 'role_name': 'Staff', 'posted_at': '2026-12-11 10:05', 'comm_text': 'Consultation request sent to community.'}],
    9: [{'username': 'Carly Simon', 'role_name': 'Staff', 'posted_at': '2026-12-12 09:30', 'comm_text': 'Family permission still to be confirmed.'}],
}


def get_user(user_id):
    return next((u for u in USERS if u['user_id'] == user_id), None)


def get_users():
    return USERS


def get_requests():
    """All access requests, with the requester and item filled in."""
    return [_fill(r) for r in VIEW_REQUESTS]


def get_requests_for_user(user_id):
    return [_fill(r) for r in VIEW_REQUESTS if r['user_id'] == user_id]


# Adds requester name, email and item title to a request row. With MySQL this is a JOIN.
def _fill(request_row):
    row = dict(request_row)
    user = get_user(row['user_id'])
    item = get_item(row['item_id'])
    row['username'] = user['username'] if user else 'Unknown'
    row['email'] = user['email'] if user else ''
    row['title'] = item['title'] if item else 'Unknown item'
    return row


def get_comments(item_id):
    return COMMENTS.get(item_id, [])


# ---- DEMO LOGIN (TEMPORARY) ----
# Every sample user shares one demo password so the site can be shown before the database is connected.
# The real database stores a different hash per user. Delete this section when login uses MySQL.
from werkzeug.security import generate_password_hash, check_password_hash

DEMO_PASSWORD = 'password'  # demo logins: any email in USERS above, with this password

_demo_hash = generate_password_hash(DEMO_PASSWORD)
for _user in USERS:
    _user['password_hash'] = _demo_hash


def find_user_by_email(email):
    email = email.strip().lower()
    return next((u for u in USERS if u['email'].lower() == email), None)


# BACK END: returns the user only if the email exists, the account is active and the password hash matches.
def check_login(email, password):
    """Return the user if the email and password are right and the account is active, else None."""
    user = find_user_by_email(email)
    if user and user['isActive'] and check_password_hash(user['password_hash'], password):
        return user
    return None


# DATABASE: INSERT into users. Passwords are always stored hashed, never as plain text.
def create_user(username, email, password):
    """Demo only: kept in memory, lost when the server restarts. New users are always Public."""
    user = {'user_id': max(u['user_id'] for u in USERS) + 1, 'username': username.strip(),
            'email': email.strip(), 'role_name': 'Public', 'isActive': True,
            'password_hash': generate_password_hash(password)}
    USERS.append(user)
    return user


# ---- DEMO WRITES (TEMPORARY): kept in memory only, lost when the server restarts ----
from datetime import date

ITEM_TYPES = ['Book', 'Article', 'Artwork', 'Photo', 'Video', 'Audio', 'Manuscript', 'Language preservation material']
COMMUNITIES = ['Wurundjeri', 'Noongar', 'Arrernte', 'Pitjantjatjara', 'Kaurna', 'Wiradjuri', 'Gamilaraay', 'Tiwi', 'Meriam']
ACCESS_LEVELS = ['Public', 'Restricted', 'Private']
REVIEW_STATUSES = ['Pending', 'Under review', 'Reviewed']


def protocol_names(ids):
    wanted = {int(i) for i in ids if str(i).isdigit()}
    return [name for pid, name in PROTOCOLS if pid in wanted]


# DATABASE: INSERT or UPDATE items, then rewrite this item's rows in item_protocol.
def save_item(data, protocol_ids, item_id=None):
    fields = ['title', 'author', 'publish_date', 'item_description', 'sensitivity_note', 'type_name',
              'com_name', 'language_group', 'access_level', 'review_status', 'image_file']
    values = {f: data.get(f, '').strip() for f in fields}
    if item_id is None:
        item = {'item_id': max(i['item_id'] for i in ITEMS) + 1}
        ITEMS.append(item)
    else:
        item = get_item(item_id)
    item.update(values)
    item['protocols'] = protocol_names(protocol_ids)
    return item


def delete_item(item_id):
    ITEMS[:] = [i for i in ITEMS if i['item_id'] != item_id]
    VIEW_REQUESTS[:] = [r for r in VIEW_REQUESTS if r['item_id'] != item_id]
    COMMENTS.pop(item_id, None)


def get_user_request(user_id, item_id):
    return next((r for r in VIEW_REQUESTS if r['user_id'] == user_id and r['item_id'] == item_id), None)


def add_request(item_id, user_id, purpose, visit_date):
    row = {'request_id': max([r['request_id'] for r in VIEW_REQUESTS] or [0]) + 1, 'item_id': item_id,
           'user_id': user_id, 'purpose': purpose.strip(), 'visit_date': visit_date,
           'view_status': 'Pending', 'submitted_at': date.today().isoformat()}
    VIEW_REQUESTS.append(row)
    return row


# DATABASE: UPDATE view_request. The Pending check stops a request being decided twice.
def decide_request(request_id, status, note, decided_by):
    for row in VIEW_REQUESTS:
        if row['request_id'] == request_id and row['view_status'] == 'Pending':
            row.update(view_status=status, decided_by=decided_by, decision_note=note.strip())
            return row
    return None


def add_comment(item_id, user, text):
    from datetime import datetime
    COMMENTS.setdefault(item_id, []).append({
        'username': user['username'],
        'role_name': 'Elder' if user['role_name'] == 'Community Reviewer/Elder' else
                     'Staff' if user['role_name'] == 'Library Staff' else user['role_name'],
        'posted_at': datetime.now().strftime('%Y-%m-%d %H:%M'), 'comm_text': text.strip()})


def record_decision(item_id, access_level, reason, protocol_ids):
    item = get_item(item_id)
    item['access_level'] = access_level
    item['review_status'] = 'Reviewed'
    item['protocols'] = protocol_names(protocol_ids)
    item['decision_reason'] = reason.strip()


def update_user(user_id, role_name, is_active):
    user = get_user(user_id)
    if user and role_name in ROLES:
        user['role_name'] = role_name
        user['isActive'] = is_active
    return user
