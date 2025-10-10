
# # core/urls.py
# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import CustomerViewSet, ConsoleViewSet, GameSessionViewSet

# # Create a router and register our viewsets
# router = DefaultRouter()
# router.register(r'customers', CustomerViewSet, basename='customer')
# router.register(r'consoles', ConsoleViewSet, basename='console')
# router.register(r'gamesessions', GameSessionViewSet, basename='gamesession')

# # The API URLs are now determined automatically by the router
# urlpatterns = [
#     path('', include(router.urls)),
# ]



# core/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CustomerViewSet,
    ConsoleViewSet,
    GameSessionViewSet,
    update_plug_info,   # ⬅️ import the new view
)

# Create a router and register our viewsets
router = DefaultRouter()
router.register(r'customers', CustomerViewSet, basename='customer')
router.register(r'consoles', ConsoleViewSet, basename='console')
router.register(r'gamesessions', GameSessionViewSet, basename='gamesession')

# The API URLs are now determined automatically by the router
urlpatterns = [
    path('', include(router.urls)),
    path('plug/update/', update_plug_info, name='update_plug_info'),  # ⬅️ admin-only endpoint
]
