from django.test import TestCase
from django.urls import reverse

from .models import MyUser


class RegistrationTests(TestCase):
	def test_auth_page_shows_login_and_hides_registration_initially(self):
		response = self.client.get(reverse("account_App:auth"))

		self.assertContains(response, 'id="login-pane"')
		self.assertContains(response, 'id="register-pane"')
		self.assertContains(response, 'id="register-pane" class="auth-pane auth-form" role="tabpanel" hidden')

	def test_registration_saves_user_and_logs_them_in(self):
		response = self.client.post(reverse("account_App:register"), {
			"full_name": "Test User",
			"phone": "09123456789",
			"email": "test@example.com",
			"date_of_birth": "2000-01-01",
			"password": "strong-password-123",
		})

		user = MyUser.objects.get(phone="09123456789")
		self.assertTrue(user.check_password("strong-password-123"))
		self.assertEqual(user.full_name, "Test User")
		self.assertEqual(response.status_code, 302)
		self.assertEqual(response.url, reverse("home_App:home"))
		self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

	def test_duplicate_phone_displays_registration_error(self):
		MyUser.objects.create_user(
			phone="09123456789",
			email="existing@example.com",
			date_of_birth="2000-01-01",
			password="strong-password-123",
		)

		response = self.client.post(reverse("account_App:register"), {
			"full_name": "Another User",
			"phone": "09123456789",
			"email": "new@example.com",
			"date_of_birth": "2000-01-01",
			"password": "strong-password-123",
		})

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "این شماره موبایل قبلاً ثبت شده است.")
		self.assertEqual(MyUser.objects.count(), 1)
