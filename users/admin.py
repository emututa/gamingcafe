


# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# from .models import CustomUser

# class UserProfileInline(admin.StackedInline):
#     model = UserProfile
#     can_delete = False
#     verbose_name_plural = "Profile"
#     fk_name = "user"

# class CustomUserAdmin(BaseUserAdmin):
#     inlines = (UserProfileInline,)
#     list_display = ('first_name', 'is_staff', 'is_superuser')
#     list_select_related = ('userprofile',)

#     def get_inline_instances(self, request, obj=None):
#         if not obj:
#             return []
#         return super(CustomUserAdmin, self).get_inline_instances(request, obj)

# # Register CustomUser directly
# admin.site.register(CustomUser, CustomUserAdmin)




from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import CustomUser  # Assuming you have a CustomUser model

class CustomUserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_superuser')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email')
    ordering = ('username',)

# Unregister default User if needed
from django.contrib.auth.models import User
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

# Register your CustomUser model
admin.site.register(CustomUser, CustomUserAdmin)
