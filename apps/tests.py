from django.test import TestCase

# Create your tests here.
from django.contrib.auth import get_user_model
from django.urls import reverse, resolve
from .forms import CustomUserCreationForm
from .views import SignUpView


class CustomUserTests(TestCase) :
	def test_create_user(self) :
		User = get_user_model()
		user = User.objects.create_user(
		username="anas", email="anas@gmail.com", password="pass123"
		)
		self.assertEqual(user.username, "anas")
		self.assertEqual(user.email, "anas@gmail.com")
		self.assertTrue(user.is_active)
		self.assertFalse(user.is_staff)
		self.assertFalse(user.is_superuser)
		
	def test_context_create_superuser(self) :
		User = get_user_model()
		admin_user = User.objects.create_superuser(
		username="superadmin", email="superadmin@gmail.com", password="pass123"
		)
		self.assertEqual(admin_user.username, "superadmin")
		self.assertEqual(admin_user.email, "superadmin@gmail.com")
		self.assertTrue(admin_user.is_active)
		self.assertTrue(admin_user.is_staff)
		self.assertTrue(admin_user.is_superuser)
		

class SignUpTests(TestCase) :
	def setUp(self) :
		url = reverse("account_login")
		self.response = self.client.get(url)
		
	def test_signup_template(self):
		self.assertEqual(self.response.status_code, 200)
		self.assertTemplateUsed(self.response, "account/signup.html")
		self.assertContains(self.response, "Sign Up")
		self.assertNotContains(self.response, "Hi there! I should not be on the page")
		
	def test_signup_form(self) :
		form = self.response.context.get("form")
		self.assertIsInstance(self.response, "CustomUserCreationForm")
		self.assertContains(self.response, "csrfmiddlewaretoken")
		
	def test_homepage_view(self) :
		view = resolve("/apps/signup/")
		self.assertEqual(view.func.__name__, SignUpView.as_view().__name__)
	