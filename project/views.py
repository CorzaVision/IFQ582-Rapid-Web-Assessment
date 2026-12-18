"""silverpine Library website, the pages

what users see is in the templates folder and static/css/style.css
this file decides what each page does and who is allowed to use it
models.py gets and saves the data in the database
forms.py checks what users type into the forms
"""
# libraries are ready-made code we borrow so we don't write everything ourselves
import secrets  # makes the random secret codes for forms
from functools import wraps  # lets the permission check wrap a page without changing it

# flask is the library that runs the website, these are the parts of it we use
# render_template = shows a page, redirect/url_for = sends the user to another page
# session = remembers who is logged in, request = what the user sent, abort = stops with an error, flash = pop-up message
from flask import Blueprint, render_template, redirect, url_for, session, request, abort, flash

from project import forms  # checks what users type
from project import models as data  # gets and saves everything in the database

main = Blueprint('main', __name__)  # the group of pages, project/__init__.py adds it to the website


# stops a form from being sent unless it has this visit's secret code
@main.before_app_request
def csrf_protect():
    """refuses a form if its secret code is missing or wrong"""
    if request.method == 'POST':
        sent = request.form.get('csrf_token', '')
        expected = session.get('_csrf', '')
        if not expected or not secrets.compare_digest(sent, expected):
            abort(400)


# gives every page the secret code to put in its forms
@main.app_context_processor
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
@main.app_context_processor
def inject_can():
    return {'can': can}


def require_permission(permission):
    """put this above a page to protect it, not logged in goes to the login page, the wrong role gets Access denied"""
    def decorator(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            if session.get('role_name') is None:
                return redirect(url_for('main.login'))
            if not can(permission):
                abort(403)
            return view(*args, **kwargs)
        return wrapper
    return decorator


# home page: shows the items with search and type filter
@main.route('/')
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


# add item page
@main.route('/item/new', methods=['GET', 'POST'])
@require_permission('edit_items')
def new_item():
    if request.method == 'POST':
        errors = forms.check_item_form(request.form)
        if errors:
            for message in errors:
                flash(message, 'danger')
            return render_template('item_form.html', editing=False, item=request.form,
                                   **item_form_context()), 400
        saved = data.save_item(request.form, request.form.getlist('protocols'))
        flash('"' + saved['title'] + '" has been added.', 'success')
        return redirect(url_for('main.item', item_id=saved['item_id']))
    return render_template('item_form.html', editing=False, **item_form_context())


# edit item page
@main.route('/item/<int:item_id>/edit', methods=['GET', 'POST'])
@require_permission('edit_items')
def edit_item(item_id):
    existing = data.get_item(item_id)
    if existing is None:
        abort(404)
    if request.method == 'POST':
        errors = forms.check_item_form(request.form)
        if errors:
            for message in errors:
                flash(message, 'danger')
            form_values = dict(request.form, item_id=item_id, protocols=data.protocol_names(request.form.getlist("protocols")))
            return render_template("item_form.html", editing=True, item=form_values, **item_form_context()), 400
        data.save_item(request.form, request.form.getlist('protocols'), item_id)
        flash('Changes saved.', 'success')
        return redirect(url_for('main.item', item_id=item_id))
    return render_template('item_form.html', editing=True, item=existing, **item_form_context())


# deletes an item
@main.route('/item/<int:item_id>/delete', methods=['POST'])
@require_permission('edit_items')
def delete_item(item_id):
    existing = data.get_item(item_id)
    if existing is None:
        abort(404)
    data.delete_item(item_id)
    flash('"' + existing['title'] + '" has been deleted.', 'success')
    return redirect(url_for('main.index'))


# item details page
@main.route('/item/<int:item_id>')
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
@main.route('/item/<int:item_id>/request', methods=['POST'])
@require_permission('request_access')
def request_access(item_id):
    item = data.get_item(item_id)
    if item is None:
        abort(404)
    if item['access_level'] != 'Restricted':
        abort(403)
    errors = forms.check_access_request(request.form)
    if errors:
        for message in errors:
            flash(message, 'danger')
    elif data.get_user_request(session['user_id'], item_id):
        flash('You have already requested access to this item.', 'warning')
    else:
        # saves the request so staff can approve or reject it
        data.add_request(item_id, session['user_id'], request.form['purpose'], request.form['visit_date'].strip())
        flash('Your request has been submitted. Staff will review it.', 'success')
    return redirect(url_for('main.item', item_id=item_id))


# assessment page for an item
@main.route('/assessment/<int:item_id>')
@require_permission('assessment')
def assessment(item_id):
    item = data.get_item(item_id)
    if item is None:
        abort(404)
    return render_template('assessment.html', item=item, protocols=data.get_protocols(),
                           comments=data.get_comments(item_id))


# adds a comment on an item
@main.route('/assessment/<int:item_id>/comment', methods=['POST'])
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
    return redirect(url_for('main.assessment', item_id=item_id))


# saves the Elder's final decision on an item
@main.route('/assessment/<int:item_id>/decision', methods=['POST'])
@require_permission('decide')
def record_decision(item_id):
    if data.get_item(item_id) is None:
        abort(404)
    errors = forms.check_decision(request.form, data.ACCESS_LEVELS)
    if errors:
        for message in errors:
            flash(message, 'danger')
    else:
        level = request.form['access_level']
        # saves the decision and reason, and who made it
        data.record_decision(item_id, level, request.form['decision_reason'], request.form.getlist('protocols'),
                             session['user_id'])
        flash('Decision saved. The item is now ' + level + '.', 'success')
    return redirect(url_for('main.assessment', item_id=item_id))


# login page
@main.route('/login', methods=['GET', 'POST'])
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
        return redirect(url_for('main.index'))
    return render_template('login.html')


# create account page, new accounts are always Public users
@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        errors = forms.check_register_form(request.form, bool(data.find_user_by_email(email)))
        if errors:
            for message in errors:
                flash(message, 'danger')
            return render_template('register.html'), 400
        # saves the new account, the password is stored scrambled
        data.create_user(request.form['username'].strip(), email, request.form['password'])
        flash('Your account has been created. You can log in now.', 'success')
        return redirect(url_for('main.login'))
    return render_template('register.html')


# page where staff see all requests to view items
@main.route('/requests')
@require_permission('requests')
def requests():
    return render_template('requests.html', requests=data.get_requests())


# Staff approve or reject a request
@main.route('/requests/<int:request_id>/decide', methods=['POST'])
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
    return redirect(url_for('main.requests'))


# page where a user sees their own requests
@main.route('/my-requests')
@require_permission('my_requests')
def my_requests():
    return render_template('my_requests.html',
                           requests=data.get_requests_for_user(session.get('user_id')))


# Admin page listing all users
@main.route('/admin/users')
@require_permission('admin_users')
def admin_users():
    return render_template('admin_users.html', users=data.get_users(), roles=data.get_roles())


# Admin changes a user's role or switches them off
@main.route('/admin/users/<int:user_id>/update', methods=['POST'])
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
    return redirect(url_for('main.admin_users'))


# logs the user out
@main.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.index'))


# these four show a friendly error page instead of a crash:
# 400 bad form, 403 not allowed, 404 page not found, 500 something broke
@main.app_errorhandler(400)
def bad_request(error):
    return render_template('error.html', code=400, heading='Request not accepted',
                           message='Your form could not be checked. Please go back, refresh the page and try again.'), 400


@main.app_errorhandler(403)
def forbidden(error):
    return render_template('error.html', code=403, heading='Access denied',
                           message="You don't have permission to view this page. Try logging in with a different account."), 403


@main.app_errorhandler(404)
def page_not_found(error):
    return render_template('error.html', code=404, heading='Page not found',
                           message="We couldn't find what you were looking for. It may have been moved or removed."), 404


@main.app_errorhandler(500)
def server_error(error):
    return render_template('error.html', code=500, heading='Something went wrong',
                           message='An error happened on our side. Please try again in a moment.'), 500
