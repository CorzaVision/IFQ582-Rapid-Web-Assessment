"""checks what the user typed into each form before anything is saved
every function gives back a list of problems, an empty list means the form is fine
"""
from datetime import date, datetime  # used to check the visit date


# checks the item form is filled in properly and lists what is missing
def check_item_form(form):
    errors = []
    for field, label in (('title', 'a title'), ('author', 'an author'), ('type_name', 'an item type'),
                         ('com_name', 'a community'), ('access_level', 'an access level')):
        if not form.get(field, '').strip():
            errors.append('Please enter ' + label + '.') if field in ('title', 'author') else \
                errors.append('Please choose ' + label + '.')
    return errors


# checks the request to view a Restricted item has a reason and a real date that is not in the past
def check_access_request(form):
    errors = []
    if not form.get('purpose', '').strip():
        errors.append('Please enter a reason for viewing.')
    visit_date = form.get('visit_date', '').strip()
    if not visit_date:
        errors.append('Please choose a visit date.')
    else:
        try:
            day = datetime.strptime(visit_date, '%Y-%m-%d').date()
        except ValueError:
            errors.append('Please enter a valid visit date.')
        else:
            if day < date.today():
                errors.append('The visit date cannot be in the past.')
    return errors


# checks the create account form
def check_register_form(form, email_taken):
    errors = []
    email = form.get('email', '').strip()
    password = form.get('password', '')
    if not form.get('username', '').strip():
        errors.append('Please enter your full name.')
    if '@' not in email or '.' not in email.split('@')[-1]:
        errors.append('Please enter a valid email address.')
    if len(password) < 8:
        errors.append('Your password must be at least 8 characters.')
    if password != form.get('confirm_password', ''):
        errors.append('The two passwords do not match.')
    if email_taken:
        errors.append('An account with that email already exists.')
    return errors


# checks the Elder's decision has a real access level and a reason
def check_decision(form, access_levels):
    errors = []
    if form.get('access_level', '') not in access_levels:
        errors.append('Please choose an access level.')
    if not form.get('decision_reason', '').strip():
        errors.append('Please give a reason for the decision.')
    return errors
