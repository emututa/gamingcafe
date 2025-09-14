
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed

class ApprovedJWTAuthentication(JWTAuthentication):
    """
    Ensures that only users with is_approved=True or superusers can authenticate.
    JWTAuthentication.get_user() calls `get_user` in parent; override to add check.
    """
    def get_user(self, validated_token):
        user = super().get_user(validated_token)
        if user.is_superuser:
            return user
        if not getattr(user, "is_approved", False):
            raise AuthenticationFailed("Account pending admin approval.")
        return user
