from django.test import TestCase


class HomeViewTests(TestCase):
    def test_home_path_displays_homepage(self):
        response = self.client.get('/home', follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, '/home/', status_code=301)
        self.assertTemplateUsed(response, 'home.html')
