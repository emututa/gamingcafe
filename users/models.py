from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # superuser remains the real admin
    is_approved = models.BooleanField(default=False)  # must be set True by real admin
    # is_staff can still be used to mark staff members
