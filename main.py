"""Silverpine Library: Flask web app (IFQ582 Assignment 2).

How the project is split (MVC):
  VIEW        templates/*.html and static/style.css       FRONT END
  CONTROLLER  this file: routes, permissions, validation   BACK END
  MODEL       sample_data.py now, MySQL queries later      DATABASE (swap one file)

Tags used in the comments below:
  # FRONT END:  which template or page a route shows
  # BACK END:   what the code decides (rules, validation, who may do it)
  # DATABASE:   which sample_data function becomes a MySQL query
  # TEMP:       demo-only code that must be deleted before submission

BACK END NEEDED (the pages and routes are done; this is what is left):
  1. Connect to MySQL and replace each sample_data function with a real query.
  2. Real login: check password hashes in the users table and keep the session.
  3. Save everything to the database: items, requests, comments, decisions, users.
  4. Remove the TEMP code, turn debug off, and set a real SECRET_KEY.
"""
import os
import secrets
from functools import wraps

from flask import Flask, render_template, redirect, url_for, session, request, abort, flash
import sample_data  # TEMP / DATABASE: demo data; every sample_data call below becomes a MySQL query

# ---- BACK END: app setup ----
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-change-me')  # set SECRET_KEY in the real environment
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax')
DEBUG = os.environ.get('FLASK_DEBUG') == '1'  # BACK END: debug is OFF unless FLASK_DEBUG=1 (must be off at submission)


# ---- BACK END: form security (CSRF) ----
# Every POST form carries a hidden csrf_token (FRONT END: see the hidden input in each form).
# A POST without the matching token is refused with a 400 page.
@app.before_request
def csrf_protect():
    """Reject any form post that does not carry this session's secret token."""
    if request.method == 'POST':
        sent = request.form.get('csrf_token', '')
        expected = session.get('_csrf', '')
        if not expected or not secrets.compare_digest(sent, expected):
            abort(400)


# BACK END: makes csrf_token() available inside every template.
@app.context_processor
def inject_csrf_token():
    def csrf_token():
        if '_csrf' not in session:
            session['_csrf'] = secrets.token_hex(16)
        return session['_csrf']
    return {'csrf_token': csrf_token}


# ---- PERMISSIONS: the one place that says which roles can do what ----
# Remove a role from a line and that role loses the page, its button and its navbar link.
# Add a role name to give it access. No database change is needed.
PERMISSIONS = {
    'assessment':     ('Library Staff', 'Community Reviewer/Elder', 'Admin'),  # assessment pages and comments
    'decide':         ('Community Reviewer/Elder', 'Admin'),                   # final access decision
    'requests':       ('Library Staff', 'Admin'),                              # review access requests
    'edit_items':     ('Library Staff', 'Admin'),                              # add, edit and delete items
    'request_access': ('Public',),                                             # ask to view a restricted item
    'my_requests':    ('Public',),                                             # see my own requests
    'admin_users':    ('Admin',),                                              # manage users
}


# BACK END: can('requests') is True when the logged-in role is allowed. Templates use it to show or hide links and buttons.
def can(permission):
    return session.get('role_name') in PERMISSIONS.get(permission, ())


# BACK END: makes can() available inside every template.
@app.context_processor
def inject_can():
    return {'can': can}


# BACK END: route-level access control. Put @require_permission('name') under a route to lock it.
#   guest -> redirected to /login, wrong role -> 403 Access denied page.
def require_permission(permission):
    """Route-level access control: guests go to the login page, roles without the permission get a 403."""
    def decorator(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            if session.get('role_name') is None:
                return redirect(url_for('login'))
            if not can(permission):
                abort(403)
            return view(*args, **kwargs)
        return wrapper
    return decorator


# ---- ROUTES: home and items ----
# FRONT END: templates/index.html   BACK END: search + type filter   DATABASE: get_items()
# Which items show depends on the role (see visible_levels in sample_data.py).
@app.route('/')
def index():
    role = session.get('role_name')
    search = request.args.get('q', '')
    type_name = request.args.get('type', '')
    items = sample_data.get_items(role, search, type_name)
    return render_template('index.html', items=items, type_name=type_name)


# BACK END: lists that fill the dropdowns and tick boxes on the add/edit item form.
# DATABASE: these lists become queries on item_type, community and cultural_protocol.
def item_form_context(**extra):
    return dict(item_types=sample_data.ITEM_TYPES, communities=sample_data.COMMUNITIES,
                access_levels=sample_data.ACCESS_LEVELS, review_statuses=sample_data.REVIEW_STATUSES,
                protocols=sample_data.PROTOCOLS, **extra)


# BACK END: server-side validation for the item form (the browser checks are not enough on their own).
def check_item_form(form):
    errors = []
    for field, label in (('title', 'a title'), ('author', 'an author'), ('type_name', 'an item type'),
                         ('com_name', 'a community'), ('access_level', 'an access level')):
        if not form.get(field, '').strip():
            errors.append('Please enter ' + label + '.') if field in ('title', 'author') else \
                errors.append('Please choose ' + label + '.')
    return errors


# FRONT END: templates/item_form.html   BACK END: validate, then save   DATABASE: save_item() -> INSERT into items + item_protocol
# Locked to roles with the 'edit_items' permission.
@app.route('/item/new', methods=['GET', 'POST'])
@require_permission('edit_items')
def new_item():
    if request.method == 'POST':
        errors = check_item_form(request.form)
        if errors:
            for message in errors:
                flash(message, 'danger')
            return render_template('item_form.html', editing=False, item=request.form,
                                   **item_form_context()), 400
        saved = sample_data.save_item(request.form, request.form.getlist('protocols'))
        flash('"' + saved['title'] + '" has been added.', 'success')
        return redirect(url_for('item', item_id=saved['item_id']))
    return render_template('item_form.html', editing=False, **item_form_context())


# Same form, pre-filled.   DATABASE: get_item() + save_item() -> SELECT then UPDATE items, item_protocol
@app.route('/item/<int:item_id>/edit', methods=['GET', 'POST'])
@require_permission('edit_items')
def edit_item(item_id):
    existing = sample_data.get_item(item_id)
    if existing is None:
        abort(404)
    if request.method == 'POST':
        errors = check_item_form(request.form)
        if errors:
            for message in errors:
                flash(message, 'danger')
            data = dict(request.form, item_id=item_id, protocols=sample_data.protocol_names(request.form.getlist('protocols')))
            return render_template('item_form.html', editing=True, item=data, **item_form_context()), 400
        sample_data.save_item(request.form, request.form.getlist('protocols'), item_id)
        flash('Changes saved.', 'success')
        return redirect(url_for('item', item_id=item_id))
    return render_template('item_form.html', editing=True, item=existing, **item_form_context())


# BACK END: POST only. DATABASE: delete_item() -> DELETE from items (and its requests/comments).
@app.route('/item/<int:item_id>/delete', methods=['POST'])
@require_permission('edit_items')
def delete_item(item_id):
    existing = sample_data.get_item(item_id)
    if existing is None:
        abort(404)
    sample_data.delete_item(item_id)
    flash('"' + existing['title'] + '" has been deleted.', 'success')
    return redirect(url_for('index'))


# FRONT END: templates/item.html   DATABASE: get_item(), get_user_request()
# BACK END: unknown id -> 404, item hidden from this role -> 403.
@app.route('/item/<int:item_id>')
def item(item_id):
    item = sample_data.get_item(item_id)
    if item is None:
        abort(404)
    if item['access_level'] not in sample_data.visible_levels(session.get('role_name')):
        abort(403)
    my_request = sample_data.get_user_request(session.get('user_id'), item_id)
    return render_template('item.html', item=item, my_request=my_request)


# ---- ROUTES: access requests ----
# A Public user asks to view a Restricted item (the form is on item.html).
# BACK END: needs the 'request_access' permission, item must be Restricted, no duplicate request.
# DATABASE: add_request() -> INSERT into view_request (status Pending, linked to item and user).
@app.route('/item/<int:item_id>/request', methods=['POST'])
@require_permission('request_access')
def request_access(item_id):
    item = sample_data.get_item(item_id)
    if item is None:
        abort(404)
    if item['access_level'] != 'Restricted':
        abort(403)
    purpose = request.form.get('purpose', '').strip()
    visit_date = request.form.get('visit_date', '').strip()
    if not purpose or not visit_date:
        flash('Please enter a visit date and a reason for viewing.', 'danger')
    elif sample_data.get_user_request(session['user_id'], item_id):
        flash('You have already requested access to this item.', 'warning')
    else:
        sample_data.add_request(item_id, session['user_id'], purpose, visit_date)
        flash('Your request has been submitted. Staff will review it.', 'success')
    return redirect(url_for('item', item_id=item_id))


# ---- ROUTES: item assessment ----
# FRONT END: templates/assessment.html   DATABASE: get_item(), get_comments() -> items, comments, item_protocol
@app.route('/assessment/<int:item_id>')
@require_permission('assessment')
def assessment(item_id):
    item = sample_data.get_item(item_id)
    if item is None:
        abort(404)
    return render_template('assessment.html', item=item, protocols=sample_data.PROTOCOLS,
                           comments=sample_data.get_comments(item_id))


# BACK END: comment is required.   DATABASE: add_comment() -> INSERT into comments
@app.route('/assessment/<int:item_id>/comment', methods=['POST'])
@require_permission('assessment')
def add_comment(item_id):
    if sample_data.get_item(item_id) is None:
        abort(404)
    text = request.form.get('comm_text', '').strip()
    if text:
        sample_data.add_comment(item_id, sample_data.get_user(session['user_id']), text)
        flash('Comment posted.', 'success')
    else:
        flash('Please write a comment first.', 'danger')
    return redirect(url_for('assessment', item_id=item_id))


# BACK END: only roles with the 'decide' permission (Elder, Admin). Level and reason are required.
# DATABASE: record_decision() -> UPDATE items (access_level, review_status), replace item_protocol rows, save the reason in assessment
@app.route('/assessment/<int:item_id>/decision', methods=['POST'])
@require_permission('decide')
def record_decision(item_id):
    if sample_data.get_item(item_id) is None:
        abort(404)
    level = request.form.get('access_level', '')
    reason = request.form.get('decision_reason', '').strip()
    if level not in sample_data.ACCESS_LEVELS or not reason:
        flash('Please choose an access level and give a reason.', 'danger')
    else:
        sample_data.record_decision(item_id, level, reason, request.form.getlist('protocols'))
        flash('Decision saved. The item is now ' + level + '.', 'success')
    return redirect(url_for('assessment', item_id=item_id))


# ---- ROUTES: login, register, logout ----
# FRONT END: templates/login.html   DATABASE: check_login() -> SELECT from users, compare password_hash
# BACK END: on success the session holds user_id, username and role_name (the navbar and can() read these).
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = sample_data.check_login(request.form.get('email', ''), request.form.get('password', ''))
        if user is None:
            flash('Incorrect email or password.', 'danger')
            return render_template('login.html'), 401
        session.clear()
        session['user_id'] = user['user_id']
        session['username'] = user['username']
        session['role_name'] = user['role_name']
        flash('Welcome back, ' + user['username'] + '.', 'success')
        return redirect(url_for('index'))
    return render_template('login.html')


# FRONT END: templates/register.html   BACK END: validate name, email, password length, matching passwords, unique email
# DATABASE: find_user_by_email(), create_user() -> INSERT into users with a HASHED password, role 'Public'.
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        errors = []
        if not username:
            errors.append('Please enter your full name.')
        if '@' not in email or '.' not in email.split('@')[-1]:
            errors.append('Please enter a valid email address.')
        if len(password) < 8:
            errors.append('Your password must be at least 8 characters.')
        if password != request.form.get('confirm_password', ''):
            errors.append('The two passwords do not match.')
        if sample_data.find_user_by_email(email):
            errors.append('An account with that email already exists.')
        if errors:
            for message in errors:
                flash(message, 'danger')
            return render_template('register.html'), 400
        sample_data.create_user(username, email, password)
        flash('Your account has been created. You can log in now.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')


# ---- ROUTES: reviewing access requests (Library Staff, Admin) ----
# FRONT END: templates/requests.html   DATABASE: get_requests() -> view_request joined to users and items
@app.route('/requests')
@require_permission('requests')
def requests():
    return render_template('requests.html', requests=sample_data.get_requests())


# BACK END: Approved or Rejected only; a request already decided cannot be decided again.
# DATABASE: decide_request() -> UPDATE view_request SET view_status (the table has no decided_by/decision_note columns yet).
@app.route('/requests/<int:request_id>/decide', methods=['POST'])
@require_permission('requests')
def decide_request(request_id):
    decision = request.form.get('decision', '')
    if decision not in ('Approved', 'Rejected'):
        abort(400)
    staff = sample_data.get_user(session['user_id'])
    row = sample_data.decide_request(request_id, decision, request.form.get('decision_note', ''), staff['username'])
    if row is None:
        flash('That request has already been decided.', 'warning')
    else:
        flash('Request ' + decision.lower() + '.', 'success')
    return redirect(url_for('requests'))


# FRONT END: templates/my_requests.html   Public users see only their own requests.   DATABASE: get_requests_for_user()
@app.route('/my-requests')
@require_permission('my_requests')
def my_requests():
    return render_template('my_requests.html',
                           requests=sample_data.get_requests_for_user(session.get('user_id')))


# ---- ROUTES: user management (Admin) ----
# FRONT END: templates/admin_users.html   DATABASE: get_users() -> users
@app.route('/admin/users')
@require_permission('admin_users')
def admin_users():
    return render_template('admin_users.html', users=sample_data.get_users(), roles=sample_data.ROLES)


# BACK END: an admin cannot demote or deactivate themselves.   DATABASE: update_user() -> UPDATE users SET role_name, isActive
@app.route('/admin/users/<int:user_id>/update', methods=['POST'])
@require_permission('admin_users')
def update_user(user_id):
    user = sample_data.get_user(user_id)
    if user is None:
        abort(404)
    role_name = request.form.get('role_name', user['role_name'])
    is_active = request.form.get('is_active') == '1'
    if user_id == session['user_id'] and (role_name != 'Admin' or not is_active):
        flash("You can't remove your own Admin access or deactivate yourself.", 'warning')
    else:
        sample_data.update_user(user_id, role_name, is_active)
        flash('Updated ' + user['username'] + '.', 'success')
    return redirect(url_for('admin_users'))


# BACK END: clears the whole session.
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


# TEMP: previews each role without a password. DELETE PREVIEW_USERS and dev_role() before submission.
PREVIEW_USERS = {'Admin': 1, 'Public': 2, 'Community Reviewer/Elder': 3, 'Library Staff': 4}


@app.route('/dev/role/<path:role_name>')
def dev_role(role_name):
    if role_name not in PREVIEW_USERS:
        abort(404)
    user = sample_data.get_user(PREVIEW_USERS[role_name])
    session['role_name'] = user['role_name']
    session['user_id'] = user['user_id']
    session['username'] = user['username']
    return redirect(url_for('index'))


# ---- ERROR PAGES (FRONT END: templates/error.html shows all four) ----
@app.errorhandler(400)
def bad_request(error):
    return render_template('error.html', code=400, heading='Request not accepted',
                           message='Your form could not be checked. Please go back, refresh the page and try again.'), 400


@app.errorhandler(403)
def forbidden(error):
    return render_template('error.html', code=403, heading='Access denied',
                           message="You don't have permission to view this page. Try logging in with a different account."), 403


@app.errorhandler(404)
def page_not_found(error):
    return render_template('error.html', code=404, heading='Page not found',
                           message="We couldn't find what you were looking for. It may have been moved or removed."), 404


@app.errorhandler(500)
def server_error(error):
    return render_template('error.html', code=500, heading='Something went wrong',
                           message='An error happened on our side. Please try again in a moment.'), 500


# BACK END: run with  python main.py  (debug off unless FLASK_DEBUG=1)
if __name__ == '__main__':
    app.run(debug=DEBUG)
