from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser
from account_App.validators import phone_validator


class MyUserManager(BaseUserManager):
    def create_user(self, phone, date_of_birth, password=None, email=None, full_name=""):
        """
        Creates and saves a User with the given email, date of
        birth and password.
        """
        if not phone:
            raise ValueError("کابر گرامی . وارد کردن شماره موبایل ضروری است .")

        if not email:
            raise ValueError("ایمیل ضروری است.")

        user = self.model(
            phone=phone,
            date_of_birth=date_of_birth,
            email=self.normalize_email(email),
            full_name=full_name,
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, date_of_birth, email, password=None):
        """
        Creates and saves a superuser with the given email, date of
        birth and password.
        """
        user = self.create_user(
            phone,
            email=email,
            password=password,
            date_of_birth=date_of_birth,
        )
        user.is_admin = True
        user.save(using=self._db)
        return user


class MyUser(AbstractBaseUser):
    full_name = models.CharField(max_length=150, blank=True, verbose_name="نام و نام خانوادگی")
    email = models.EmailField(
        verbose_name="email address",
        max_length=255,
        unique=True,
    )

    phone = models.CharField(
        max_length=11,
        unique=True,
        validators=[phone_validator],
        verbose_name="شماره تلفن",
    )
    date_of_birth = models.DateField(verbose_name="تاریخ تولد")
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False, verbose_name='ادمین')

    objects = MyUserManager()

    USERNAME_FIELD = "phone"
    REQUIRED_FIELDS = ["date_of_birth", "email"]

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True

    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True

    @property
    def is_staff(self):
        "Is the user a member of staff?"
        # Simplest possible answer: All admins are staff
        return self.is_admin