

# from django.urls import path
# from .views import (
#     RegisterView,
#     PendingUsersView,
#     ApproveUserView,
#     UpdateAdminPhoneNumberView  # new view
# )

# urlpatterns = [
#     path("register/", RegisterView.as_view(), name="register"),
#     path("pending/", PendingUsersView.as_view(), name="pending-users"),
#     path("approve/<int:pk>/", ApproveUserView.as_view(), name="approve-user"),
#     path("update-phone/", UpdateAdminPhoneNumberView.as_view(), name="update-phone"),  
# ]



from django.urls import path
from .views import (
    RegisterView,
    PendingUsersView,
    ApproveUserView,
    UpdateAdminProfileView  # updated view replacing phone-only
)

urlpatterns = [
    # User registration
    path("register/", RegisterView.as_view(), name="register"),

    # List pending users (admin only)
    path("pending/", PendingUsersView.as_view(), name="pending-users"),

    # Approve user (admin only) → sends welcome email automatically
    path("approve/<int:pk>/", ApproveUserView.as_view(), name="approve-user"),

    # Update admin profile (can add extra fields later)
    path("update-profile/", UpdateAdminProfileView.as_view(), name="update-profile"),
]
