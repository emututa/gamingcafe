from django.urls import path
from .views import RegisterView, PendingUsersView, ApproveUserView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("pending/", PendingUsersView.as_view(), name="pending-users"),
    path("approve/<int:pk>/", ApproveUserView.as_view(), name="approve-user"),
]

