

# # users/serializers.py
# from rest_framework import serializers
# from .models import CustomUser, UserProfile

# # Serializer for listing user info
# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = CustomUser
#         fields = ["id", "username", "email", "is_staff", "is_superuser", "is_approved"]
#         read_only_fields = ["is_staff", "is_superuser", "is_approved"]

# # Serializer for user registration
# class UserRegistrationSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = CustomUser
#         fields = ["username", "email", "password"]
#         extra_kwargs = {"password": {"write_only": True}}

#     def create(self, validated_data):
#         user = CustomUser.objects.create_user(
#             username=validated_data["username"],
#             email=validated_data.get("email", ""),
#             password=validated_data["password"],
#         )
#         # is_approved is False by default
#         return user

# # Serializer for UserProfile (admin phone number)
# class UserProfileSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = UserProfile
#         fields = ["phone_number"]
#         extra_kwargs = {
#             "phone_number": {"required": True}  # Force admin to provide a number
#         }



# users/serializers.py
from rest_framework import serializers
from .models import CustomUser


# Serializer for listing user info
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["id", "username", "email", "is_staff", "is_superuser", "is_approved"]
        read_only_fields = ["is_staff", "is_superuser", "is_approved"]


# Serializer for user registration
class UserRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["username", "email", "password"]
        extra_kwargs = {
            "password": {"write_only": True},
            "email": {"required": True},  # Make email required
        }

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )
        return user
