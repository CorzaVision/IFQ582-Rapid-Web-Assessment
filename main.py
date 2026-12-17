"""silverpine Library website

what users see is in the templates folder and static/style.css
this file decides what each page does and who is allowed to use it
models.py gets and saves the data in the database
sample_data.py is temporary practice data and gets deleted before we hand in
"""
# libraries are ready-made code we borrow so we don't write everything ourselves
import os  # reads settings from the computer, like the secret key
import secrets  # makes the random secret codes for forms
from functools import wraps  # lets the permission check wrap a page without changing it

# flask is the library that runs the website, these are the parts of it we use
# Flask = the website itself, render_template = shows a page, redirect/url_for = sends the user to another page
# session = remembers who is logged in, request = what the user sent, abort = stops with an error, flash = pop-up message
from flask import Flask, render_template, redirect, url_for, session, request, abort, flash
# uses the real database (models.py), setting DATA_SOURCE=demo uses the practice data instead
if os.environ.get('DATA_SOURCE', 'mysql') == 'demo':
    import sample_data as data  # TEMPORARY practice data, delete before we hand in
else:
    import models as data
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-change-me')  # the secret used to protect logins, set a real one before we hand in
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax')
DEBUG = os.environ.get('FLASK_DEBUG') == '1'  # debug is off unless FLASK_DEBUG=1, it must be off when we hand in
# stops a form from being sent unless it has this visit's secret code
@app.before_request
def csrf_protect():
    """refuses a form if its secret code is missing or wrong"""
    if request.method == 'POST':
        sent = request.form.get('csrf_token', '')
        expected = session.get('_csrf', '')
        if not expected or not secrets.compare_digest(sent, expected):
            abort(400)
# gives every page the secret code to put in its forms
@app.context_processor
def inject_csrf_token():
    def csrf_token():
        if '_csrf' not in session:
            session['_csrf'] = secrets.token_hex(16)
        return session['_csrf']
    return {'csrf_token': csrf_token}


# who is allowed to do what, this one list controls the whole site
# take a role off a line and they lose that page, its button and its menu link
# add a role to a line to give them access
PERMISSIONS = {
    # Library Staff = the people who run the library
    'assessment':     ('Library Staff', 'Community Reviewer/Elder', 'Admin'),  # assessment pages and comments
    'decide':         ('Community Reviewer/Elder', 'Admin'),                   # final access decision
    'requests':       ('Library Staff', 'Admin'),                              # review access requests
    'edit_items':     ('Library Staff', 'Admin'),                              # add, edit and delete items
    'request_access': ('Public',),                                             # ask to view a restricted item
    'my_requests':    ('Public',),                                             # see my own requests
    'admin_users':    ('Admin',),                                              # manage users
}
# says yes if the logged-in user's role is allowed to do this
def can(permission):
    return session.get('role_name') in PERMISSIONS.get(permission, ())
# lets every page use can() to show or hide buttons and links
@app.context_processor
def inject_can():
    return {'can': can}
def require_permission(permission):
    """put this above a page to protect it, not logged in goes to the login page, the wrong role gets Access denied"""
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
# home page: shows the items with search and type filter
@app.route('/')
def index():
    role = session.get('role_name')
    search = request.args.get('q', '')
    type_name = request.args.get('type', '')
    # gets the items this user is allowed to see, using the search box and type buttons
    items = data.get_items(role, search, type_name)
    return render_template('index.html', items=items, type_name=type_name)
# gets the lists that fill the dropdown boxes on the item form
def item_form_context(**extra):
    return dict(item_types=data.get_item_types(), communities=data.get_communities(),
                access_levels=data.ACCESS_LEVELS, review_statuses=data.REVIEW_STATUSES,
                protocols=data.get_protocols(), **extra)
# checks the item form is filled in properly and lists what is missing
def check_item_form(form):
    errors = []
    for field, label in (('title', 'a title'), ('author', 'an author'), ('type_name', 'an item type'),
                         ('com_name', 'a community'), ('access_level', 'an access level')):
        if not form.get(field, '').strip():
            errors.append('Please enter ' + label + '.') if field in ('title', 'author') else \
                errors.append('Please choose ' + label + '.')
    return errors
# add item page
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
        saved = data.save_item(request.form, request.form.getlist('protocols'))
        flash('"' + saved['title'] + '" has been added.', 'success')
        return redirect(url_for('item', item_id=saved['item_id']))
    return render_template('item_form.html', editing=False, **item_form_context())
# edit item page
@app.route('/item/<int:item_id>/edit', methods=['GET', 'POST'])
@require_permission('edit_items')
def edit_item(item_id):
    existing = data.get_item(item_id)
    if existing is None:
        abort(404)
    if request.method == 'POST':
        errors = check_item_form(request.form)
        if errors:
            for message in errors:
                flash(message, 'danger')
            form_values = dict(request.form, item_id=item_id, protocols=data.protocol_names(request.form.getlist("protocols")))
            return render_template("item_form.html", editing=True, item=form_values, **item_form_context()), 400
        data.save_item(request.form, request.form.getlist('protocols'), item_id)
        flash('Changes saved.', 'success')
        return redirect(url_for('item', item_id=item_id))
    return render_template('item_form.html', editing=True, item=existing, **item_form_context())
# deletes an item
@app.route('/item/<int:item_id>/delete', methods=['POST'])
@require_permission('edit_items')
def delete_item(item_id):
    existing = data.get_item(item_id)
    if existing is None:
        abort(404)
    data.delete_item(item_id)
    flash('"' + existing['title'] + '" has been deleted.', 'success')
    return redirect(url_for('index'))
# item details page
@app.route('/item/<int:item_id>')
def item(item_id):
    # gets the item, if it doesn't exist show the page not found page, if this user is not allowed to see it show access denied
    item = data.get_item(item_id)
    if item is None:
        abort(404)
    if item['access_level'] not in data.visible_levels(session.get('role_name')):
        abort(403)
    my_request = data.get_user_request(session.get('user_id'), item_id)
    return render_template('item.html', item=item, my_request=my_request)
# sends a request to view a Restricted item
@app.route('/item/<int:item_id>/request', methods=['POST'])
@require_permission('request_access')
def request_access(item_id):
    item = data.get_item(item_id)
    if item is None:
        abort(404)
    if item['access_level'] != 'Restricted':
        abort(403)
    purpose = request.form.get('purpose', '').strip()
    visit_date = request.form.get('visit_date', '').strip()
    if not purpose or not visit_date:
        flash('Please enter a visit date and a reason for viewing.', 'danger')
    elif data.get_user_request(session['user_id'], item_id):
        flash('You have already requested access to this item.', 'warning')
    else:
        # saves the request so staff can approve or reject it
        data.add_request(item_id, session['user_id'], purpose, visit_date)
        flash('Your request has been submitted. Staff will review it.', 'success')
    return redirect(url_for('item', item_id=item_id))
# assessment page for an item
@app.route('/assessment/<int:item_id>')
@require_permission('assessment')
def assessment(item_id):
    item = data.get_item(item_id)
    if item is None:
        abort(404)
    return render_template('assessment.html', item=item, protocols=data.get_protocols(),
                           comments=data.get_comments(item_id))
# adds a comment on an item
@app.route('/assessment/<int:item_id>/comment', methods=['POST'])
@require_permission('assessment')
def add_comment(item_id):
    if data.get_item(item_id) is None:
        abort(404)
    text = request.form.get('comm_text', '').strip()
    if text:
        # saves the comment on this item
        data.add_comment(item_id, data.get_user(session['user_id']), text)
        flash('Comment posted.', 'success')
    else:
        flash('Please write a comment first.', 'danger')
    return redirect(url_for('assessment', item_id=item_id))
# saves the Elder's final decision on an item
@app.route('/assessment/<int:item_id>/decision', methods=['POST'])
@require_permission('decide')
def record_decision(item_id):
    if data.get_item(item_id) is None:
        abort(404)
    level = request.form.get('access_level', '')
    reason = request.form.get('decision_reason', '').strip()
    if level not in data.ACCESS_LEVELS or not reason:
        flash('Please choose an access level and give a reason.', 'danger')
    else:
        # saves the Elder's decision and reason
        data.record_decision(item_id, level, reason, request.form.getlist('protocols'))
        flash('Decision saved. The item is now ' + level + '.', 'success')
    return redirect(url_for('assessment', item_id=item_id))
# login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # finds the user by email and checks the password is right
        user = data.check_login(request.form.get('email', ''), request.form.get('password', ''))
        if user is None:
            flash('Incorrect email or password.', 'danger')
            return render_template('login.html'), 401
        # login worked, so remember who this is for the rest of their visit
        session.clear()
        session['user_id'] = user['user_id']
        session['username'] = user['username']
        session['role_name'] = user['role_name']
        flash('Welcome back, ' + user['username'] + '.', 'success')
        return redirect(url_for('index'))
    return render_template('login.html')
# create account page, new accounts are always Public users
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
        if data.find_user_by_email(email):
            errors.append('An account with that email already exists.')
        if errors:
            for message in errors:
                flash(message, 'danger')
            return render_template('register.html'), 400
        # saves the new account, the password is stored scrambled
        data.create_user(username, email, password)
        flash('Your account has been created. You can log in now.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')
# page where staff see all requests to view items
@app.route('/requests')
@require_permission('requests')
def requests():
    return render_template('requests.html', requests=data.get_requests())
# Staff approve or reject a request
@app.route('/requests/<int:request_id>/decide', methods=['POST'])
@require_permission('requests')
def decide_request(request_id):
    decision = request.form.get('decision', '')
    if decision not in ('Approved', 'Rejected'):
        abort(400)
    # marks the request Approved or Rejected, but only if nobody has decided it yet
    row = data.decide_request(request_id, decision, request.form.get('decision_note', ''), session['user_id'])
    if row is None:
        flash('That request has already been decided.', 'warning')
    else:
        flash('Request ' + decision.lower() + '.', 'success')
    return redirect(url_for('requests'))
# page where a user sees their own requests
@app.route('/my-requests')
@require_permission('my_requests')
def my_requests():
    return render_template('my_requests.html',
                           requests=data.get_requests_for_user(session.get('user_id')))
# Admin page listing all users
@app.route('/admin/users')
@require_permission('admin_users')
def admin_users():
    return render_template('admin_users.html', users=data.get_users(), roles=data.get_roles())
# Admin changes a user's role or switches them off
@app.route('/admin/users/<int:user_id>/update', methods=['POST'])
@require_permission('admin_users')
def update_user(user_id):
    user = data.get_user(user_id)
    if user is None:
        abort(404)
    role_name = request.form.get('role_name', user['role_name'])
    is_active = request.form.get('is_active') == '1'
    if user_id == session['user_id'] and (role_name != 'Admin' or not is_active):
        flash("You can't remove your own Admin access or deactivate yourself.", 'warning')
    else:
        # saves the user's new role and whether they can log in
        data.update_user(user_id, role_name, is_active)
        flash('Updated ' + user['username'] + '.', 'success')
    return redirect(url_for('admin_users'))
# logs the user out
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


# TEMPORARY: lets us switch role without logging in, for the demo. Delete PREVIEW_USERS and dev_role() before we hand in
PREVIEW_USERS = {'Admin': 1, 'Public': 2, 'Community Reviewer/Elder': 3, 'Library Staff': 4}


@app.route('/dev/role/<path:role_name>')
def dev_role(role_name):
    if role_name not in PREVIEW_USERS:
        abort(404)
    user = data.get_user(PREVIEW_USERS[role_name])
    session['role_name'] = user['role_name']
    session['user_id'] = user['user_id']
    session['username'] = user['username']
    return redirect(url_for('index'))
# these four show a friendly error page instead of a crash:
# 400 bad form, 403 not allowed, 404 page not found, 500 something broke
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
if __name__ == '__main__':
    app.run(debug=DEBUG)
