from flask import Flask, render_template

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

if __name__ == '__main__':
    app.run(debug=True)
