from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError, transaction
from django.shortcuts import render, redirect
from .models import MyUser
from django.views import View
from account_App.forms import LoginForm, RegisterForm


# Create your views here.

class UserLogin(View):
    def get(self, request):
        form = LoginForm()
        register_form = RegisterForm()
        return render(request, "account_App/auth.html", {
            'form': form,
            'register_form': register_form,
        })

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(username=cd["phone"], password=cd["password"])
            if user is not None:
                login(request, user)
                return redirect("home_App:home")
            else:
                form.add_error("phone", "invalid phone number")
        else:
            form.add_error("phone", "invalid phone ")

        return render(request, "account_App/auth.html", {
            'form': form,
            'register_form': RegisterForm(),
        })


class UserRegister(View):
    def get(self, request):
        register = RegisterForm()
        return render(request, "account_App/auth.html", {
            'form': LoginForm(),
            'register_form': register,
        })

    def post(self, request):
        register = RegisterForm(request.POST)
        if register.is_valid():
            cd = register.cleaned_data
            try:
                with transaction.atomic():
                    user = MyUser.objects.create_user(
                        phone=cd["phone"],
                        date_of_birth=cd["date_of_birth"],
                        password=cd["password"],
                        email=cd["email"],
                        full_name=cd["full_name"],
                    )
            except IntegrityError:
                register.add_error(None, "این شماره موبایل یا ایمیل قبلاً ثبت شده است.")
            else:
                login(request, user, backend="django.contrib.auth.backends.ModelBackend")
                return redirect("home_App:home")

        return render(request, "account_App/auth.html", {
            'form': LoginForm(),
            'register_form': register,
            'active_pane': 'register',
        })
