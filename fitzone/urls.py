from django.contrib import admin
from django.urls import path
from gym import views

admin.site.site_header = "FitZone Admin"
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("enquiry/", views.enquiry, name="enquiry"),
]
