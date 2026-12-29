from django.contrib import admin
from django.test import TestCase
from lalafo.models import Advertisement


class AdvertisementTests(TestCase):
    def test_lists(self):
        Advertisement.objects.create(title="<New phone>", description="Test", price=1000)
        Advertisement.objects.create(title="Old laptop", description="Test", price=5000, is_sold=True)
        response = self.client.get("/lalafo/")
        self.assertContains(response, "&lt;New phone&gt;")
        self.assertContains(response, "Old laptop")
        self.assertContains(response, "Sold")
        active = self.client.get("/lalafo/active/")
        self.assertContains(active, "&lt;New phone&gt;")
        self.assertNotContains(active, "Old laptop")
        self.assertTrue(admin.site.is_registered(Advertisement))
