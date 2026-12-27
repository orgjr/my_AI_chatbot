import datetime as dt
import math
from uuid import uuid4

from django.db import models
from django.utils import timezone

from .validators import validate_digits

# Create your models here.


class User(models.Model):
    uuid = models.UUIDField(default=uuid4, editable=False, primary_key=True)
    name = models.CharField(max_length=128)
    birth_day = models.IntegerField(validators=validate_digits(1, 31))
    birth_month = models.IntegerField(validators=validate_digits(1, 12))
    birth_year = models.IntegerField(validators=validate_digits(1900, 9999))
    email = models.EmailField()
    phone_country_code = models.IntegerField()
    phone_number = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name

    @property
    def age(self):
        today = timezone.localdate()
        birth_date = dt.date(self.birth_year, self.birth_month, self.birth_day)
        age = (today - birth_date) / dt.timedelta(days=365)
        return math.floor(age)

    @property
    def birth_date(self):
        return dt.date(self.birth_year, self.birth_month, self.birth_day)
