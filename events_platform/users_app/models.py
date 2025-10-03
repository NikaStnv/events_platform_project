from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
from config.constants import UserType, ErrorMessages, ValidationErrors


class CustomUserManager(BaseUserManager):

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError(ErrorMessages.REQUERED_EMAIL)
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('user_type', UserType.SUPERUSER)
        if extra_fields.get('is_staff') is not True:
            raise ValueError(ValidationErrors.SUPERUSER_STATUS)
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(ValidationErrors.SUPERUSER_STATUS)
        return self.create_user(email, password, **extra_fields)

    def active_user(self):
        return self.filter(is_active=True)


class CustomUsers(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField('email', unique=True)
    phone = models.CharField('phone', max_length=10, unique=True, blank=True)
    first_name = models.CharField('first name', max_length=30, blank=True)
    last_name = models.CharField('last name', max_length=50, blank=True)
    date_of_birth = models.DateField('date of birth', null=True, blank=True)
    user_type = models.CharField(max_length=25, choices=UserType.choices, default=UserType.CLIENT)
    is_staff = models.BooleanField('staff status', default=False)
    created_at = models.DateTimeField('created', default=timezone.now)
    updated_at = models.DateTimeField('last updated', auto_now=True)
    is_active = models.BooleanField('active', default=True)



    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    class Meta:
        verbose_name = 'user'
        verbose_name_plural = 'users'
        ordering = ['email', 'last_name', 'first_name']
        
    def __str__(self):
        return f'{self.email} ({self.get_full_name()})'

    def get_full_name(self):
        return f'{self.first_name} {self.last_name}'.strip()

