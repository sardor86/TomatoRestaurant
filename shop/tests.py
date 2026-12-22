from django.contrib.auth import get_user_model
from django.test import TestCase

from base.models import MenuGroupModel, MenuModel
from .models import Rating


class ShopViewsTests(TestCase):
    def setUp(self):
        self.group = MenuGroupModel.objects.create(name='Mains')
        self.meal = MenuModel.objects.create(
            title='Tomato soup', description='Fresh soup', full_description='A bowl of fresh tomato soup.',
            price=12, image='menu_images/soup.jpg', specials=False, group=self.group,
        )

    def test_shop_pages_render_and_missing_meal_is_404(self):
        self.assertEqual(self.client.get('/shop/').status_code, 200)
        self.assertEqual(self.client.get(f'/shop/menu/group/{self.group.id}/').status_code, 200)
        self.assertEqual(self.client.get(f'/shop/meal/info/{self.meal.id}/').status_code, 200)
        self.assertEqual(self.client.get('/shop/meal/info/999/').status_code, 404)

    def test_authenticated_user_can_create_and_update_rating(self):
        user = get_user_model().objects.create_user('reviewer', password='StrongPass!945')
        self.client.force_login(user)
        path = f'/shop/rating/{self.meal.id}'
        self.assertEqual(self.client.post(path, {'rating': '4', 'comment': 'Tasty'}).status_code, 200)
        self.assertEqual(Rating.objects.get().rating, 4)
        self.client.post(path, {'rating': '5', 'comment': 'Excellent'})
        rating = Rating.objects.get()
        self.assertEqual(rating.rating, 5)
        self.assertEqual(rating.comment, 'Excellent')

    def test_invalid_rating_does_not_create_record(self):
        user = get_user_model().objects.create_user('reviewer', password='StrongPass!945')
        self.client.force_login(user)
        response = self.client.post(f'/shop/rating/{self.meal.id}', {'rating': '8', 'comment': 'Bad'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Rating.objects.count(), 0)
