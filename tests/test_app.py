"""Run from the repo folder with:  python -m unittest discover -s tests -v
the tests use the practice data in demo_data.py, not the MySQL database"""
import importlib
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))  # so "project" can be imported
sys.path.insert(0, HERE)                   # so "demo_data" can be imported
sys.dont_write_bytecode = True

import demo_data
from project import create_app, views

app = create_app()  # building the site does not open the database, only a page that needs it does
views.data = demo_data  # the pages use the practice data for these tests

PAGES = ['/', '/item/6', '/item/new', '/assessment/6', '/requests', '/my-requests', '/admin/users']
ROLES = ['Public', 'Library Staff', 'Community Reviewer/Elder', 'Admin']
USER_FOR_ROLE = {'Admin': 1, 'Public': 2, 'Community Reviewer/Elder': 3, 'Library Staff': 4}
FUTURE_DATE = '2030-01-01'


class AppTest(unittest.TestCase):
    def setUp(self):
        importlib.reload(demo_data)  # fresh sample data for every test
        views.data = demo_data
        app.testing = True

    def client(self, role=None):
        c = app.test_client()
        with c.session_transaction() as s:
            s['_csrf'] = 'test-token'
            if role:
                user = demo_data.get_user(USER_FOR_ROLE[role])  # pretend this person is already logged in
                s['user_id'] = user['user_id']
                s['username'] = user['username']
                s['role_name'] = user['role_name']
        return c

    def post(self, c, url, data=None, **kw):
        return c.post(url, data=dict(data or {}, csrf_token='test-token'), **kw)

    # ---- access control ----
    def test_guests_are_sent_to_login_or_refused(self):
        c = self.client()
        for page in PAGES[2:]:
            self.assertEqual(c.get(page).status_code, 302, page)
        self.assertEqual(c.get('/item/6').status_code, 403)  # restricted item hidden from guests

    def test_role_page_matrix(self):
        expected = {
            'Public':                   [200, 200, 403, 403, 403, 200, 403],
            'Library Staff':            [200, 200, 200, 200, 200, 403, 403],
            'Community Reviewer/Elder': [200, 200, 403, 200, 403, 403, 403],
            'Admin':                    [200, 200, 200, 200, 200, 403, 200],
        }
        for role in ROLES:
            c = self.client(role)
            self.assertEqual([c.get(p).status_code for p in PAGES], expected[role], role)

    def test_invalid_ids_give_404(self):
        c = self.client('Admin')
        for url in ('/item/999', '/item/999/edit', '/assessment/999', '/nope'):
            self.assertEqual(c.get(url).status_code, 404, url)

    def test_no_back_door_login_route(self):
        self.assertEqual(self.client().get('/dev/role/Admin').status_code, 404)

    # ---- CSRF ----
    def test_post_without_token_is_rejected(self):
        c = self.client('Library Staff')
        self.assertEqual(c.post('/requests/1/decide', data={'decision': 'Approved'}).status_code, 400)
        self.assertEqual(demo_data.VIEW_REQUESTS[0]['view_status'], 'Pending')

    # ---- login and register ----
    def test_login_and_logout(self):
        c = self.client()
        bad = self.post(c, '/login', {'email': 'jsmith@gmail.com', 'password': 'wrong'})
        self.assertEqual(bad.status_code, 401)
        ok = self.post(c, '/login', {'email': 'JSmith@gmail.com', 'password': demo_data.DEMO_PASSWORD})
        self.assertEqual(ok.status_code, 302)
        self.assertEqual(c.get('/admin/users').status_code, 200)
        c.get('/logout')
        self.assertEqual(c.get('/admin/users').status_code, 302)

    def test_register_validation_and_new_user_is_public(self):
        c = self.client()
        bad = self.post(c, '/register', {'username': '', 'email': 'x', 'password': 'a', 'confirm_password': 'b'})
        self.assertEqual(bad.status_code, 400)
        dup = self.post(c, '/register', {'username': 'A', 'email': 'jsmith@gmail.com',
                                         'password': 'longenough1', 'confirm_password': 'longenough1'})
        self.assertEqual(dup.status_code, 400)
        ok = self.post(c, '/register', {'username': 'New Person', 'email': 'new@example.com',
                                        'password': 'longenough1', 'confirm_password': 'longenough1'})
        self.assertEqual(ok.status_code, 302)
        self.assertEqual(demo_data.find_user_by_email('new@example.com')['role_name'], 'Public')

    # ---- visibility ----
    def test_item_visibility_by_role(self):
        counts = {}
        for role in (None, 'Public', 'Library Staff'):
            counts[role] = self.client(role).get('/').get_data(as_text=True).count('View item')
        self.assertEqual(counts, {None: 9, 'Public': 15, 'Library Staff': 16})

    def test_search_filter_and_no_results(self):
        c = self.client()
        self.assertEqual(c.get('/?type=Audio').get_data(as_text=True).count('View item'), 2)
        self.assertIn('No items match', c.get('/?q=zzzz').get_data(as_text=True))

    # ---- access requests ----
    def test_request_approve_flow(self):
        public, staff = self.client('Public'), self.client('Library Staff')
        self.post(public, '/item/8/request', {'visit_date': FUTURE_DATE, 'purpose': 'Study'})
        request_id = max(r['request_id'] for r in demo_data.VIEW_REQUESTS)
        self.assertEqual(demo_data.VIEW_REQUESTS[-1]['user_id'], 2)
        again = self.post(public, '/item/8/request', {'visit_date': FUTURE_DATE, 'purpose': 'Again'}, follow_redirects=True)
        self.assertIn('already requested', again.get_data(as_text=True))
        self.post(staff, f'/requests/{request_id}/decide', {'decision': 'Approved', 'decision_note': 'ok'})
        self.assertEqual(demo_data.VIEW_REQUESTS[-1]['view_status'], 'Approved')
        self.assertIn('Approved', public.get('/item/8').get_data(as_text=True))

    def test_request_needs_a_valid_future_date(self):
        public = self.client('Public')
        before = len(demo_data.VIEW_REQUESTS)
        for bad_date in ('', 'not a date', '2020-01-01'):
            self.post(public, '/item/8/request', {'visit_date': bad_date, 'purpose': 'Study'})
        self.assertEqual(len(demo_data.VIEW_REQUESTS), before)

    def test_public_cannot_decide_requests(self):
        self.assertEqual(self.post(self.client('Public'), '/requests/1/decide', {'decision': 'Approved'}).status_code, 403)

    # ---- items ----
    def test_item_add_edit_delete(self):
        staff = self.client('Library Staff')
        empty = self.post(staff, '/item/new', {'title': '', 'author': ''})
        self.assertEqual(empty.status_code, 400)
        self.post(staff, '/item/new', {'title': 'Demo', 'author': 'Me', 'type_name': 'Book', 'com_name': 'Tiwi',
                                       'access_level': 'Public', 'review_status': 'Pending'})
        new_id = max(i['item_id'] for i in demo_data.ITEMS)
        self.assertEqual(demo_data.get_item(new_id)['title'], 'Demo')
        self.post(staff, f'/item/{new_id}/edit', {'title': 'Demo 2', 'author': 'Me', 'type_name': 'Book',
                                                  'com_name': 'Tiwi', 'access_level': 'Private'})
        self.assertEqual(demo_data.get_item(new_id)['access_level'], 'Private')
        self.post(staff, f'/item/{new_id}/delete')
        self.assertIsNone(demo_data.get_item(new_id))

    # ---- assessment ----
    def test_only_elders_decide(self):
        self.assertEqual(self.post(self.client('Library Staff'), '/assessment/6/decision',
                                   {'access_level': 'Public', 'decision_reason': 'x'}).status_code, 403)
        self.post(self.client('Community Reviewer/Elder'), '/assessment/6/decision',
                  {'access_level': 'Public', 'decision_reason': 'Consulted', 'protocols': ['4']})
        self.assertEqual(demo_data.get_item(6)['access_level'], 'Public')

    def test_comment(self):
        self.post(self.client('Library Staff'), '/assessment/6/comment', {'comm_text': 'Hello'})
        self.assertEqual(demo_data.get_comments(6)[-1]['comm_text'], 'Hello')

    # ---- admin ----
    def test_admin_cannot_demote_self(self):
        admin = self.client('Admin')
        self.post(admin, '/admin/users/1/update', {'role_name': 'Public'})
        self.assertEqual(demo_data.get_user(1)['role_name'], 'Admin')
        self.post(admin, '/admin/users/5/update', {'role_name': 'Library Staff', 'is_active': '1'})
        self.assertEqual(demo_data.get_user(5)['role_name'], 'Library Staff')


if __name__ == '__main__':
    unittest.main()
