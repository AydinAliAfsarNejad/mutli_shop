from account_App.models import *
from django import forms
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError


class UserCreationForm(forms.ModelForm):
    """A form for creating new users. Includes all the required
    fields, plus a repeated password."""

    password1 = forms.CharField(label="گذرواژه", widget=forms.PasswordInput)
    password2 = forms.CharField(
        label="تکرار گذرواژه", widget=forms.PasswordInput
    )

    class Meta:
        model = MyUser
        fields = ["phone", "email", "date_of_birth"]

    def clean_password2(self):
        # Check that the two password entries match
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords don't match")
        return password2

    def save(self, commit=True):
        # Save the provided password in hashed format
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class UserChangeForm(forms.ModelForm):
    """A form for updating users. Includes all the fields on
    the user, but replaces the password field with admin's
    disabled password hash display field.
    """

    password = ReadOnlyPasswordHashField()

    class Meta:
        model = MyUser
        fields = [
            "phone", "full_name", "email", "password", "date_of_birth",
            "is_active", "is_admin",
        ]


"""
Public Validator error handling
"""


def start_with_0(value):
    if value[0] != "0":
        raise ValidationError("شماره باید با صفر شروع شود")


class LoginForm(forms.Form):
    phone = forms.CharField(widget=forms.TextInput(attrs={'class': 'input-field'}), validators=[start_with_0])
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'input-field'}))

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if len(phone) > 11:
            raise ValidationError("شماره موبایل بیشتر از 11 رقم." , code="invalid" , params={'phone': f'{phone}'})
        return phone


class RegisterForm(forms.Form):
    full_name = forms.CharField(
        max_length=150,
        label="نام و نام خانوادگی",
        widget=forms.TextInput(attrs={'class': 'input-field'}),
    )
    password = forms.CharField(
        min_length=8,
        label="رمز عبور",
        widget=forms.PasswordInput(attrs={'class': 'input-field'}),
    )
    email = forms.EmailField(
        label="ایمیل",
        widget=forms.EmailInput(attrs={'class': 'input-field'}),
    )
    phone = forms.CharField(
        max_length=12,
        label="شماره موبایل",
        widget=forms.TextInput(attrs={'class': 'input-field', 'type': 'tel'}),
    )
    date_of_birth = forms.DateField(
        label="تاریخ تولد",
        widget=forms.DateInput(attrs={'class': 'input-field', 'type': 'date'}),
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if MyUser.objects.filter(phone=phone).exists():
            raise forms.ValidationError("این شماره موبایل قبلاً ثبت شده است.")
        return phone

    def clean_email(self):
        email = self.cleaned_data['email']
        if MyUser.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("این ایمیل قبلاً ثبت شده است.")
        return email
