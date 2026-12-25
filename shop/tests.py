from django.test import TestCase
from django.urls import reverse
from .models import Order, Product

class ShopTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Wireless Earbuds", price="25.00", stock=10)

    def test_product_list_and_search(self):
        self.assertContains(self.client.get(reverse("product_list")), "Wireless Earbuds")
        self.assertContains(self.client.get(reverse("product_list"), {"q": "ear"}), "Wireless Earbuds")
        self.assertNotContains(self.client.get(reverse("product_list"), {"q": "phone"}), "Wireless Earbuds")

    def test_checkout_creates_order_and_reduces_stock(self):
        self.client.post(reverse("add_to_cart", args=[self.product.pk]))
        response = self.client.post(reverse("checkout"), {
            "name": "Test Customer", "phone": "+37120000000", "address": "Riga"})
        self.assertContains(response, "Order placed")
        self.assertEqual(Order.objects.count(), 1)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 9)
