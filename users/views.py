


# from django.shortcuts import render
# from rest_framework import generics, permissions, status
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from .models import CustomUser, UserProfile
# from .serializers import UserSerializer, UserRegistrationSerializer, UserProfileSerializer
# from rest_framework.permissions import IsAdminUser, IsAuthenticated

# # ----------------------------
# # User registration & approval
# # ----------------------------

# class RegisterView(generics.CreateAPIView):
#     queryset = CustomUser.objects.all()
#     serializer_class = UserRegistrationSerializer
#     permission_classes = [permissions.AllowAny]

# class PendingUsersView(generics.ListAPIView):
#     queryset = CustomUser.objects.filter(is_approved=False, is_superuser=False)
#     serializer_class = UserSerializer
#     permission_classes = [IsAdminUser]  # only real admin can list pending

# class ApproveUserView(APIView):
#     permission_classes = [IsAdminUser]

#     def post(self, request, pk):
#         try:
#             user = CustomUser.objects.get(pk=pk, is_superuser=False)
#         except CustomUser.DoesNotExist:
#             return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
#         user.is_approved = True
#         user.save()
#         return Response({"message": f"{user.username} approved"})


# # ----------------------------
# # Admin phone number update
# # ----------------------------

# class UpdateAdminPhoneNumberView(generics.UpdateAPIView):
#     """
#     Allow an admin to set or update their WhatsApp phone number.
#     Frontend should call this on first login if phone_number is empty.
#     """
#     serializer_class = UserProfileSerializer
#     permission_classes = [IsAuthenticated]

#     def get_object(self):
#         # Return the profile of the logged-in user
#         return self.request.user.userprofile

#     def patch(self, request, *args, **kwargs):
#         # Ensure phone_number is provided
#         phone = request.data.get("phone_number")
#         if not phone:
#             return Response({"error": "phone_number is required"}, status=status.HTTP_400_BAD_REQUEST)
#         return self.partial_update(request, *args, **kwargs)



from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import CustomUser
from .serializers import UserSerializer, UserRegistrationSerializer
from core.utils import send_welcome_email  # your email function


# ----------------------------
# User registration & approval
# ----------------------------

class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]


class PendingUsersView(generics.ListAPIView):
    queryset = CustomUser.objects.filter(is_approved=False, is_superuser=False)
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]  # only real admin can list pending


class ApproveUserView(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request, pk):
        user = get_object_or_404(CustomUser, pk=pk, is_superuser=False)

        # Approve the user
        user.is_approved = True
        user.save()

        # Send welcome email
        send_welcome_email(user)

        return Response(
            {"message": f"{user.username} approved and welcome email sent"},
            status=status.HTTP_200_OK
        )


# ----------------------------
# Admin profile update (optional)
# ----------------------------

class UpdateAdminProfileView(generics.UpdateAPIView):
    """
    Allow an admin to update their own info (username, email, etc.)
    """
    serializer_class = UserSerializer  # <-- since UserProfile is gone
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user  # direct CustomUser

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)
