"""
URL configuration for gamingcafe project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# from django.contrib import admin
# from django.urls import path

# urlpatterns = [
#     path('admin/', admin.site.urls),
# ]



from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from core.views import CustomerViewSet, ConsoleViewSet, GameSessionViewSet
from users.views import RegisterView, PendingUsersView, ApproveUserView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.views import RegisterView
from django.http import JsonResponse


router = routers.DefaultRouter()
router.register(r'customers', CustomerViewSet, basename='customers')
router.register(r'consoles', ConsoleViewSet, basename='consoles')
router.register(r'sessions', GameSessionViewSet, basename='sessions')

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/', include(router.urls)),

#     # user registration & approval endpoints
#     path('api/auth/register/', RegisterView.as_view(), name='register'),
#     path('api/auth/pending/', PendingUsersView.as_view(), name='pending-users'),
#     path('api/auth/approve/<int:pk>/', ApproveUserView.as_view(), name='approve-user'),

#     # JWT endpoints (token obtain will be normal endpoint that issues token;
#     # authentication will block unapproved users because ApprovedJWTAuthentication checks is_approved)
#     path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
# ]


# Simple homepage view
def homepage(request):
    return JsonResponse({"message": "GamingCafe API is running 🚀"})

urlpatterns = [
    path('', homepage),  # <- this is your root path
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    # user registration & approval endpoints
    path('api/auth/register/', RegisterView.as_view(), name='register'),
    path('api/auth/pending/', PendingUsersView.as_view(), name='pending-users'),
    path('api/auth/approve/<int:pk>/', ApproveUserView.as_view(), name='approve-user'),

    # JWT endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

