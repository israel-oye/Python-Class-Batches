from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


# Create your models here.
class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **other_fields):
        if not email:
            raise ValueError("The email field must be set")
        email = self.normalize_email(email=email)
        user: AbstractUser = self.model(email=email, **other_fields)
        user.set_password(raw_password=password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields['is_superuser'] = True

        return self.create_user(email=email, password=password, **extra_fields)


class CustomUser(AbstractUser):
    username = None
    email = models.EmailField(unique=True, blank=False)
    phone_number = models.CharField(blank=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return f"<User {self.email}>"