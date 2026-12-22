from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from .models import ReservationModel


class BaseViewsTests(TestCase):
    def test_public_pages_render(self):
        for path in ('/', '/menu', '/about', '/gallery', '/contact'):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)

    def test_contact_form_accepts_post(self):
        response = self.client.post('/message', {'subject': 'Question', 'message': 'Are you open today?'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Go back')

    def test_invalid_contact_form_is_rejected(self):
        self.assertEqual(self.client.post('/message', {'subject': '', 'message': ''}).status_code, 400)

    def test_reservation_is_saved(self):
        response = self.client.post('/reservation', {
            'date_time': (timezone.now() + timedelta(days=1)).strftime('%Y-%m-%dT%H:%M'),
            'name': 'Alex Guest', 'email': 'alex@example.com', 'guest': '3', 'phone': '998901234567',
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ReservationModel.objects.count(), 1)

    def test_past_reservation_is_rejected(self):
        response = self.client.post('/reservation', {
            'date_time': (timezone.now() - timedelta(days=1)).strftime('%Y-%m-%dT%H:%M'),
            'name': 'Alex Guest', 'email': 'alex@example.com', 'guest': '3', 'phone': '998901234567',
        })
        self.assertEqual(response.status_code, 400)
        self.assertEqual(ReservationModel.objects.count(), 0)
