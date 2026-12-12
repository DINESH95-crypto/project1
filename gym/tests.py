from django.contrib.auth.models import User
from django.test import TestCase
from .models import Enquiry, LoginRecord

class SiteTests(TestCase):
    def test_home_and_enquiry(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        r = self.client.post("/enquiry/", {"name": "A", "phone": "9876543210", "plan": "Monthly"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 1)

    def test_login_is_recorded(self):
        User.objects.create_user("boss", password="pass12345")
        self.client.login(username="boss", password="pass12345")
        self.assertTrue(LoginRecord.objects.filter(event="login").exists())
