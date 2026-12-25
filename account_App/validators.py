from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _


phone_validator = RegexValidator(
    regex=r"^09[0-9]{9}$",
    message=_("شماره موبایل باید ۱۱ رقم باشد و با ۰۹ شروع شود."),
    code="invalid_phone",
)
