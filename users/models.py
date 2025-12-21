from django.db import models
from django.contrib.auth.models import User as AbstractUser

# Create your models here.


class UserProfile(models.Model):
    user = models.OneToOneField(
        AbstractUser, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True, max_length=500)

    profile_picture = models.ImageField(upload_to="profile_pics/")

    def __str__(self):
        return self.user.username

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
