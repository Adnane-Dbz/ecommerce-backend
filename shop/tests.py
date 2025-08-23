
from django.test import TestCase
from .models import Shop

class ShopTestCase(TestCase):
    def setUp(self):
        Shop.objects.create(
            name="Shop 1",
            address="123 Rue de Test",
            country_code="FR",
            city="Paris",
            phone_number="0123456789"
        )

    def test_shop_exists(self):
        shop = Shop.objects.get(name="Shop 1")
        self.assertEqual(shop.city, "Paris")
        self.assertEqual(shop.country_code, "FR")
        self.assertEqual(shop.phone_number, "0123456789")
