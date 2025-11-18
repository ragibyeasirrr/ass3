from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomUser(AbstractUser):
    profile_image = models.ImageField(
        upload_to='profile', blank=True, default='profile/default.jpg')
    phone_num = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.username