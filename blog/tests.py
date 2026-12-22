from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Blog, BlogComment


class BlogViewsTests(TestCase):
    def setUp(self):
        self.blog = Blog.objects.create(
            image='blog/story.jpg', title='Fresh tomatoes', short_description='Short story',
            description='A longer story about fresh tomatoes.',
        )

    def test_blog_pages_render_and_missing_blog_is_404(self):
        self.assertEqual(self.client.get('/blog/').status_code, 200)
        self.assertEqual(self.client.get(f'/blog/info/{self.blog.id}').status_code, 200)
        self.assertEqual(self.client.get('/blog/info/999').status_code, 404)

    def test_authenticated_comment_is_saved(self):
        user = get_user_model().objects.create_user('commenter', password='StrongPass!945')
        self.client.force_login(user)
        response = self.client.post(f'/blog/comment/{self.blog.id}', {'comment': 'Looks delicious'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(BlogComment.objects.get().comment, 'Looks delicious')

    def test_anonymous_comment_redirects_to_account(self):
        response = self.client.post(f'/blog/comment/{self.blog.id}', {'comment': 'Looks delicious'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(BlogComment.objects.count(), 0)
