SILVERPINE LIBRARY - IFQ582 ASSESSMENT 2
=========================================

A Flask + MySQL web app for the Silverpine Library collection. Visitors can
browse items, public users can request access to restricted items, and library
staff, community reviewers (elders) and admins manage items and reviews.


1. WHAT YOU NEED
----------------
- Python 3.10 or newer
- MySQL Server 8.x and MySQL Workbench
- These packages (the permitted list from the brief):
    Flask 3.1.0, Flask-MySQLdb 2.0.0, mysqlclient 2.2.7,
    Werkzeug 3.1.3, Jinja2, itsdangerous, click, blinker, MarkupSafe
  Install with:
    pip install Flask==3.1.0 Flask-MySQLdb==2.0.0 mysqlclient==2.2.7 Werkzeug==3.1.3
  (or install the whole permitted requirements list if you have it)


2. SET UP THE DATABASE (do this once)
-------------------------------------
1. Open MySQL Workbench and connect to your local MySQL server.
2. File > Open SQL Script, choose project/database.sql.
3. Click the lightning bolt to run the whole script. Run it once, unmodified.
   It creates the database "silverpinelibdb" and fills it with the test data
   (16 items, 7 users, 5 access requests with 3 completed decisions, and so on).


3. CHECK THE DATABASE PASSWORD
------------------------------
The app connects with the settings in project/__init__.py:

    host      localhost
    user      root
    password  password
    database  silverpinelibdb

If your MySQL root password is different, change MYSQL_PASSWORD in
project/__init__.py to match before you start the app.


4. RUN THE APP
--------------
Open a terminal in the folder that contains run.py and run:

    python run.py

Then open http://127.0.0.1:5000/ in a browser.
Debug mode is off. Stop the app with Ctrl+C.


5. TEST LOGINS
--------------
Every account uses the password:  password

  Role                         Name            Email (login)
  ---------------------------  --------------  ---------------------------
  Admin                        James Smith     jsmith@gmail.com
  Library Staff                Jerry Roberts   Robertj@optus.com.au
  Library Staff                Carly Simon     Carly333@icloud.com
  Community Reviewer/Elder     Clay Thompson   Cthom@icloud.com
  Community Reviewer/Elder     Olivia Parker   Parkes@telstra.com.au
  Public User                  Sarah Black     sarah.black@bigpond.com
  Public User                  Peta Jackson    Jacko@reece.com.au

Not logged in (guest) you can still browse public items.
New users can sign up on the Register page and become Public Users.


6. WHAT EACH ROLE CAN DO
------------------------
Guest            Browse and search public items, view public item details.
Public User      Also sees restricted items, requests access to an item,
                 and views their own requests (My requests).
Library Staff    Sees all items, creates, edits and deletes items
                 (new items start as "Under review"),
                 views the assessment page, views access requests (cannot approve or reject).
Community        Sees all items, opens the assessment page for an item,
Reviewer/Elder   adds comments, records the review decision (access level,
                 reason and cultural protocols), and approves or rejects
                 access requests.
Admin            Full access, including Users (change roles).

A page the logged-in role is not allowed to use shows a 403 error page.
Pages that do not exist show a custom 404 page.


7. QUICK TEST PATH
------------------
1. As a guest: open the home page, search for a word, use the filters,
   open a public item. Try /item/6 (restricted) - guests see a 403 page; log in to view it.
2. Log in as Sarah Black (Public). Open a restricted item and submit an
   access request (purpose and a future visit date are required).
   Check it under My requests.
3. Log in as Jerry Roberts (Staff). Open Requests in the menu (you can see
   the request but not approve it). Add a new item with the Add item button
   on the Collection page, then edit it.
4. Log in as Clay Thompson (Elder). Open Requests and approve or reject the
   request. Then open an item's Assessment page, add a
   comment, then record a decision. The item's access level and review
   status update, and the reviewer and time are saved as a comment.
5. Log in as James Smith (Admin). Open Users in the menu and change a role.
6. Log out (top right).


8. PROJECT LAYOUT (MVC)
-----------------------
run.py                    starts the app
project/__init__.py       creates the app and database connection
project/models.py         Model: all SQL queries
project/views.py          Controller: routes, login, roles, permissions
project/forms.py          form checks
project/templates/        View: HTML pages (base.html + child pages, error.html)
project/static/css/       custom CSS (on top of Bootstrap 5.3)
project/static/img/       images folder
project/database.sql      database script


9. TROUBLESHOOTING
------------------
- "Access denied for user 'root'": the password in project/__init__.py does not
  match your MySQL password (section 3).
- "Unknown database 'silverpinelibdb'": run project/database.sql first (section 2).
- "No module named flask_mysqldb" or MySQLdb: install the packages (section 1).
  On Windows, pip needs a recent Python so the mysqlclient wheel installs.
- Port already in use: close any other app using port 5000.
- The page looks unstyled: Bootstrap loads from a CDN, so an internet
  connection is needed.




