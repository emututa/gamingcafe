

# from django.contrib import admin
# from django.contrib.auth.models import User
# from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# # from .models import Customer, Console, GameSession, UserProfile
# from .models import Customer, Console, GameSession
# from users.models import UserProfile



# class UserProfileInline(admin.StackedInline):
#     model = UserProfile
#     can_delete = False
#     verbose_name_plural = "Profile"
#     fk_name = "user"


# class UserAdmin(BaseUserAdmin):
#     inlines = (UserProfileInline,)

#     def get_inline_instances(self, request, obj=None):
#         if not obj:
#             return []
#         return super().get_inline_instances(request, obj)


# # ✅ Only unregister if User is already registered
# try:
#     admin.site.unregister(User)
# except admin.sites.NotRegistered:
#     pass

# admin.site.register(User, UserAdmin)


# # Your other models
# admin.site.register(Customer)
# admin.site.register(Console)
# admin.site.register(GameSession)


from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Customer, Console, GameSession

# If you no longer have UserProfile, we remove its inline completely
class CustomUserAdmin(BaseUserAdmin):
    # No inlines since UserProfile is gone
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_superuser')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)

# Unregister default User and register it with our custom admin
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

admin.site.register(User, CustomUserAdmin)

# Register your other models
admin.site.register(Customer)
admin.site.register(Console)
admin.site.register(GameSession)
