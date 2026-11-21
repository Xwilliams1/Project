from datetime import date, time, timedelta
from django.test import TestCase
from django.urls import reverse
from restaurant_app.models import Booking, Customer, Restaurant


class RestaurantBookingHttpTests(TestCase):
    def setUp(self):
        self.restaurant = Restaurant.objects.create(
            restaurant_name="Test Bistro",
            address="100 Main St",
            max_capacity_guests=40,
            opening_time=time(11, 0),
            closing_time=time(22, 0),
        )
        self.future_date = date.today() + timedelta(days=5)

    def test_get_pages_return_200(self):
        for route_name in ["home", "register", "login", "book"]:
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200, f"Failed GET for {route_name}")

    def test_valid_booking_post_redirects_to_confirmation(self):
        payload = {
            "restaurant": self.restaurant.pk,
            "booking_date": self.future_date.isoformat(),
            "booking_time": "19:00",
            "guest_count": 4,
            "occasion": "Birthday",
            "no_allergies": True,
            "first_name": "Jordan",
            "last_name": "Lee",
            "email": "jordan.lee@example.com",
            "phone": "555-0199",
        }
        response = self.client.post(reverse("book"), data=payload)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Booking.objects.count(), 1)

        booking = Booking.objects.first()
        self.assertEqual(response["Location"], reverse("booking_confirmed", args=[booking.pk]))
        self.assertTrue(Customer.objects.filter(email="jordan.lee@example.com").exists())

    def test_outside_hours_booking_post_is_rejected(self):
        payload = {
            "restaurant": self.restaurant.pk,
            "booking_date": self.future_date.isoformat(),
            "booking_time": "07:00",
            "guest_count": 2,
            "no_allergies": True,
            "first_name": "Sam",
            "last_name": "Patel",
            "email": "sam.patel@example.com",
        }
        response = self.client.post(reverse("book"), data=payload)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Booking.objects.count(), 0)
        self.assertContains(response, "open from 11:00 to 22:00")

    def test_duplicate_booking_post_is_rejected(self):
        payload = {
            "restaurant": self.restaurant.pk,
            "booking_date": self.future_date.isoformat(),
            "booking_time": "18:00",
            "guest_count": 2,
            "no_allergies": True,
            "first_name": "Alex",
            "last_name": "Kim",
            "email": "alex.kim@example.com",
        }
        first_resp = self.client.post(reverse("book"), data=payload)
        self.assertEqual(first_resp.status_code, 302)

        second_resp = self.client.post(reverse("book"), data=payload)
        self.assertEqual(second_resp.status_code, 200)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertContains(second_resp, "already has a booking at this date and time")
