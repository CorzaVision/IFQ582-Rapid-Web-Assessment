"""starts the website, run it with:  python run.py"""
from project import create_app  # builds the website, see project/__init__.py

app = create_app()

if __name__ == '__main__':
    app.debug = False  # debug must stay off
    app.run(debug=False)
