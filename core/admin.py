from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Customer, Console, GameSession

admin.site.register(Customer)
admin.site.register(Console)
admin.site.register(GameSession)
