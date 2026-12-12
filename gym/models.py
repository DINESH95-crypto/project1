from django.core.validators import RegexValidator
from django.db import models

class Enquiry(models.Model):
    PLANS = [(p, p) for p in ("Monthly", "Quarterly", "Yearly")]
    STATUS = [(s, s) for s in ("New", "Contacted", "Joined", "Closed")]
    name = models.CharField(max_length=80)
    phone = models.CharField(max_length=10, validators=[
        RegexValidator(r"^[6-9]\d{9}$", "Enter a 10-digit mobile number.")])
    plan = models.CharField(max_length=10, choices=PLANS)
    status = models.CharField(max_length=10, choices=STATUS, default="New")
    notes = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]
        verbose_name_plural = "Enquiries"

    def __str__(self):
        return f"{self.name} ({self.plan})"

class LoginRecord(models.Model):
    username = models.CharField(max_length=150)
    event = models.CharField(max_length=10)  # login, logout, failed
    ip = models.GenericIPAddressField(null=True, blank=True)
    time = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-time"]

    def __str__(self):
        return f"{self.username} {self.event}"
class Member(models.Model):
    user = models.OneToOneField("auth.User", on_delete=models.CASCADE)
    plan = models.CharField(max_length=10, choices=Enquiry.PLANS)

    def __str__(self):
        return f"{self.user.username} ({self.plan})"