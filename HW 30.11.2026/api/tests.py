from django.test import TestCase
from rest_framework.test import APIClient
from .models import Poem


class ApiEndpointTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        Poem.objects.create(
            title="Test Poem",
            author="Test Author",
            theme="life",
            text="A short test poem.",
        )

    def test_fortune_endpoint_returns_text(self):
        response = self.client.get("/api/fortune/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("fortune", response.data)

    def test_random_number_is_in_default_range(self):
        response = self.client.get("/api/numbers/random/")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(response.data["number"], 0)
        self.assertLessEqual(response.data["number"], 100)

    def test_number_range(self):
        response = self.client.get("/api/numbers/range/?min=10&max=20")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(response.data["number"], 10)
        self.assertLessEqual(response.data["number"], 20)

    def test_number_range_rejects_invalid_bounds(self):
        response = self.client.get("/api/numbers/range/?min=20&max=10")
        self.assertEqual(response.status_code, 400)

    def test_number_set(self):
        response = self.client.get("/api/numbers/set/?count=4&min=1&max=9&unique=true")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["numbers"]), 4)
        self.assertEqual(len(set(response.data["numbers"])), 4)

    def test_random_poem(self):
        response = self.client.get("/api/poems/random/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["author"], "Test Author")

    def test_author_and_theme_lists(self):
        self.assertEqual(self.client.get("/api/poems/authors/").status_code, 200)
        self.assertEqual(self.client.get("/api/poems/themes/").status_code, 200)

    def test_poem_titles_require_filter(self):
        response = self.client.get("/api/poems/titles/")
        self.assertEqual(response.status_code, 400)
