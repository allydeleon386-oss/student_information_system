from datetime import date

from django.core.validators import MinLengthValidator
from django.db import models


class PersonRecord(models.Model):
    first_name = models.CharField(max_length=80, blank=True, null=True, validators=[MinLengthValidator(2)])
    middle_name = models.CharField(max_length=80, blank=True, null=True)
    last_name = models.CharField(max_length=80, blank=True, null=True, validators=[MinLengthValidator(3)])
    email = models.EmailField(max_length=254, unique=True)
    address = models.CharField(max_length=255, blank=True)
    record_code = models.CharField(max_length=20, unique=True, blank=True)

    code_prefix = "XX"

    class Meta:
        abstract = True

    @property
    def name(self):
        return " ".join(part for part in (self.first_name, self.middle_name, self.last_name) if part)

    def __str__(self):
        return self.name or self.record_code

    def save(self, *args, **kwargs):
        if not self.record_code:
            year = date.today().strftime("%y")
            prefix = f"{year}-{self.code_prefix}-"
            last_code = type(self).objects.filter(record_code__startswith=prefix).order_by("-record_code").values_list("record_code", flat=True).first()
            sequence = int(last_code.rsplit("-", 1)[-1]) + 1 if last_code else 1
            self.record_code = f"{prefix}{sequence:04d}"
        super().save(*args, **kwargs)


class Student(PersonRecord):
    YEAR_LEVEL_CHOICES = [(1, "1st Year"), (2, "2nd Year"), (3, "3rd Year"), (4, "4th Year")]
    age = models.PositiveSmallIntegerField()
    course = models.CharField(max_length=50)
    year_level = models.PositiveSmallIntegerField(choices=YEAR_LEVEL_CHOICES, blank=True, null=True)
    code_prefix = "SC"

    class Meta:
        ordering = ["id"]


class Teacher(PersonRecord):
    age = models.PositiveSmallIntegerField(blank=True, null=True)
    subject = models.CharField(max_length=100)
    code_prefix = "TC"

    class Meta:
        ordering = ["id"]
