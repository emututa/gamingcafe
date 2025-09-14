
# # Create your models here.
# from django.db import models
# from django.contrib.auth.models import User

# class Customer(models.Model):
#     name = models.CharField(max_length=100)
#     phone = models.CharField(max_length=20, blank=True, null=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     loyalty_points = models.IntegerField(default=0)

#     def __str__(self):
#         return self.name

# class Console(models.Model):
#     name = models.CharField(max_length=50)  # e.g. "Console 1"
#     smart_plug_id = models.CharField(max_length=100, blank=True, null=True)  # For API mapping

#     def __str__(self):
#         return self.name

# class GameSession(models.Model):
#     console = models.ForeignKey(Console, on_delete=models.CASCADE)
#     customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
#     staff = models.ForeignKey(User, on_delete=models.CASCADE)  # who started it
#     start_time = models.DateTimeField(auto_now_add=True)
#     duration_minutes = models.IntegerField()
#     active = models.BooleanField(default=True)

#     def __str__(self):
#         return f"{self.console} - {self.customer or 'Guest'}"



from django.db import models
from django.conf import settings
from django.utils import timezone

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    loyalty_points = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class Console(models.Model):
    name = models.CharField(max_length=50)  # e.g. "Console 1"
    smart_plug_id = models.CharField(max_length=100, blank=True, null=True)  # identifier used by smart plug controller

    def __str__(self):
        return self.name

class GameSession(models.Model):
    console = models.ForeignKey(Console, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    staff = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    start_time = models.DateTimeField(auto_now_add=True)
    duration_minutes = models.IntegerField()
    active = models.BooleanField(default=True)
    ended_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        name = self.customer.name if self.customer else "Guest"
        return f"{self.console} - {name}"

    def end_time(self):
        return self.start_time + timezone.timedelta(minutes=self.duration_minutes)

    def mark_ended(self):
        self.active = False
        self.ended_at = timezone.now()
        self.save()
