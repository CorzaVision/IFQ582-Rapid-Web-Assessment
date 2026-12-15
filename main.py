from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/item/new', methods=['GET', 'POST'])
def new_item():
    return render_template('item_form.html', editing=False)

@app.route('/item/<int:item_id>/edit', methods=['GET', 'POST'])
def edit_item(item_id):
    return render_template('item_form.html', editing=True, item_id=item_id)

@app.route('/item/<int:item_id>/delete', methods=['POST'])
def delete_item(item_id):
    return render_template('item_form.html', editing=True, item_id=item_id)

@app.route('/item/<int:item_id>')
def item(item_id):
    return render_template('item.html')

@app.route('/item/<int:item_id>/request', methods=['POST'])
def request_access(item_id):
    return redirect(url_for('item', item_id=item_id))

@app.route('/assessment/<int:item_id>/comment', methods=['POST'])
def add_comment(item_id):
    return redirect(url_for('assessment', item_id=item_id))

@app.route('/assessment/<int:item_id>/decision', methods=['POST'])
def record_decision(item_id):
    return redirect(url_for('assessment', item_id=item_id))

@app.route('/assessment/<int:item_id>')
def assessment(item_id):
    return render_template('assessment.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    return render_template('register.html')

@app.route('/requests')
def requests():
    return render_template('requests.html')

@app.route('/requests/<int:request_id>/decide', methods=['POST'])
def decide_request(request_id):
    return render_template('requests.html')

@app.route('/admin/users')
def admin_users():
    return render_template('admin_users.html')

@app.route('/admin/users/<int:user_id>/update', methods=['POST'])
def update_user(user_id):
    return redirect(url_for('admin_users'))

@app.route('/my-requests')
def my_requests():
    return render_template('my_requests.html')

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
    app.run(debug=True)
