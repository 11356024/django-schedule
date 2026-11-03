from django.test import TestCase

# Create your tests here.
from django.test import SimpleTestCase
from django.urls import reverse

class ScheduleTests(SimpleTestCase):
    def test_list(self):
        response = self.client.get(reverse("schedule:list"))
        self.assertEqual(response.status_code, 200)

    def test_day_valid(self):
        response = self.client.get(reverse("schedule:by-day", kwargs={"weekday": 1}))
        self.assertEqual(response.status_code, 200)

    def test_day_invalid_404(self):
        response = self.client.get(reverse("schedule:by-day", kwargs={"weekday": 9}))
        self.assertEqual(response.status_code, 404)

    def test_search(self):
        response = self.client.get(reverse("schedule:search"), {"q": "Django"})
        self.assertEqual(response.status_code, 200)

    def test_add(self):
        response = self.client.get(reverse("schedule:add"), {"name": "計算機概論", "day": "2"})
        self.assertEqual(response.status_code, 200)
        