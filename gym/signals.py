from django.contrib.auth.signals import user_logged_in, user_logged_out, user_login_failed
from django.dispatch import receiver
from .models import LoginRecord

def save(username, event, request):
    ip = request.META.get("REMOTE_ADDR") if request else None
    LoginRecord.objects.create(username=username[:150], event=event, ip=ip)

@receiver(user_logged_in)
def logged_in(sender, request, user, **kwargs):
    save(user.get_username(), "login", request)

@receiver(user_logged_out)
def logged_out(sender, request, user, **kwargs):
    if user:
        save(user.get_username(), "logout", request)

@receiver(user_login_failed)
def failed(sender, credentials, request=None, **kwargs):
    save(credentials.get("username", ""), "failed", request)
