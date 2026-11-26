from decimal import Decimal
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Store


class StoreAPITests(APITestCase):
    def setUp(self):
        # Create two users and one store for permissions and API tests.
        self.owner = User.objects.create_user(username="owner", password="test-pass")
        self.other_user = User.objects.create_user(
            username="other", password="test-pass"
        )
        self.store = Store.objects.create(
            user=self.owner,
            name="Coffee Mug",
            description="Ceramic mug",
            price=Decimal("10.00"),
        )
        self.list_url = reverse("store-list")

    def test_list_supports_search_ordering_and_pagination(self):
        # Add different products so search and price ordering can be checked.
        Store.objects.create(
            user=self.owner,
            name="Desk",
            description="Wooden desk",
            price=Decimal("50.00"),
        )
        Store.objects.create(
            user=self.owner,
            name="Pen",
            description="Blue ink",
            price=Decimal("2.00"),
        )

        response = self.client.get(self.list_url, {"search": "coffee"})
        # Search should return only the matching store.
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["name"], "Coffee Mug")

        response = self.client.get(self.list_url, {"ordering": "price", "page_size": 2})
        # The cheapest store should appear first.
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [item["name"] for item in response.data["results"]],
            ["Pen", "Coffee Mug"],
        )
        self.assertIsNotNone(response.data["next"])

    def test_page_size_is_capped(self):
        # Create enough items to test the pagination limit.
        Store.objects.bulk_create(
            [
                Store(
                    user=self.owner,
                    name="Item {}".format(index),
                    description="Test item",
                    price=Decimal("1.00"),
                )
                for index in range(105)
            ]
        )

        response = self.client.get(self.list_url, {"page_size": 500})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # The requested 500 items should be capped at 100.
        self.assertEqual(len(response.data["results"]), 100)

    def test_create_rejects_negative_price_and_sets_owner(self):
        self.client.force_authenticate(user=self.owner)
        # A negative price should be rejected.
        payload = {
            "name": "Bad Item",
            "description": "Invalid price",
            "price": "-0.01",
        }

        response = self.client.post(self.list_url, payload)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("price", response.data)

        payload["price"] = "5.00"
        response = self.client.post(self.list_url, payload)

        # A valid store should belong to the logged-in user.
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["user"], self.owner.pk)

    def test_only_owner_can_update_store(self):
        detail_url = reverse("store-detail", args=[self.store.pk])
        # This user does not own the store, so the update should fail.
        self.client.force_authenticate(user=self.other_user)

        response = self.client.patch(detail_url, {"name": "Changed"})

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        # The store owner should be allowed to update it.
        self.client.force_authenticate(user=self.owner)
        response = self.client.patch(detail_url, {"name": "Updated"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Updated")
