"""
URL configuration for isyswear project.
"""

from django.contrib import admin
from django.urls import path, include
from users.views import home

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="root"),
    path("users/", include("users.urls")),
]
