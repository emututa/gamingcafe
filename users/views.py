from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import CustomUser
from .serializers import UserSerializer, UserRegistrationSerializer
from rest_framework.permissions import IsAdminUser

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
        try:
            user = CustomUser.objects.get(pk=pk, is_superuser=False)
        except CustomUser.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        user.is_approved = True
        user.save()
        return Response({"message": f"{user.username} approved"})
