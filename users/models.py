
# from django.conf import settings
# from django.db.models.signals import post_save
# from django.dispatch import receiver 

# # Custom user model
# class CustomUser(AbstractUser):
#     # Superuser remains the real admin
#     is_approved = models.BooleanField(default=False)  # must be set True by real admin
#     # is_staff can still be used to mark staff members




from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom user model
class CustomUser(AbstractUser):
    # Superuser remains the real admin
    is_approved = models.BooleanField(default=False)  # must be set True by admin

    def __str__(self):
        return self.username
