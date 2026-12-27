from django.core.validators import MaxValueValidator, MinValueValidator


def validate_digits(min, max):
    return MinValueValidator(min), MaxValueValidator(max)
