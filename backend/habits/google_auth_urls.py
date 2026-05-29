from django.urls import path
from .google_auth_views import GoogleLogin

urlpatterns = [
    path("", GoogleLogin.as_view(), name="google_login"),
]
