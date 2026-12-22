from django.contrib.auth import get_user_model
from django.test import TestCase


class AccountViewsTests(TestCase):
    def test_registration_creates_and_logs_in_user(self):
        response = self.client.post('/user/api/user/register', {
            'username': 'tomato-user', 'email': 'tomato@example.com',
            'password1': 'StrongPass!945', 'password2': 'StrongPass!945',
        })
        self.assertEqual(response.status_code, 200)
        user = get_user_model().objects.get(username='tomato-user')
        self.assertTrue(user.check_password('StrongPass!945'))
        self.assertEqual(int(self.client.session['_auth_user_id']), user.id)

    def test_duplicate_registration_returns_validation_error(self):
        get_user_model().objects.create_user('taken', email='taken@example.com', password='StrongPass!945')
        response = self.client.post('/user/api/user/register', {
            'username': 'taken', 'email': 'another@example.com',
            'password1': 'StrongPass!945', 'password2': 'StrongPass!945',
        })
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, 'already registered', status_code=400)

    def test_login_accepts_valid_credentials_and_rejects_invalid_ones(self):
        get_user_model().objects.create_user('tomato-user', email='tomato@example.com', password='StrongPass!945')
        good = self.client.post('/user/api/user/login', {'username': 'tomato-user', 'password': 'StrongPass!945'})
        self.assertEqual(good.status_code, 200)
        self.client.logout()
        bad = self.client.post('/user/api/user/login', {'username': 'tomato-user', 'password': 'wrong'})
        self.assertEqual(bad.status_code, 400)

    def test_account_page_renders(self):
        self.assertEqual(self.client.get('/user/').status_code, 200)
