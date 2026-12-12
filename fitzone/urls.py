from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from gym import views

admin.site.site_header = "FitZone Admin"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("enquiry/", views.enquiry, name="enquiry"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(
        template_name="auth.html", extra_context={"title": "Log in"}), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("account/", views.account, name="account"),
]