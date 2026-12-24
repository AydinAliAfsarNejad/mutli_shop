from django.urls import path

from .views import UserLogin, UserRegister


app_name = "account_App"

urlpatterns = [
    path("auth/", UserLogin.as_view(), name="auth"),
    path("register/", UserRegister.as_view(), name="register"),
]
