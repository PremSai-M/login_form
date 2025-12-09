# backend/accounts/authentication.py
from datetime import timedelta

from django.utils import timezone
from rest_framework.authentication import TokenAuthentication
from rest_framework.exceptions import AuthenticationFailed

# Token lifetime: 1 day
TOKEN_EXPIRE_DELTA = timedelta(days=1)

class ExpiringTokenAuthentication(TokenAuthentication):
    """
    TokenAuthentication that expires tokens after TOKEN_EXPIRE_DELTA.
    If a token is expired it will be deleted and authentication will fail.
    """
    def authenticate_credentials(self, key):
        model = self.get_model()
        try:
            token = model.objects.select_related('user').get(key=key)
        except model.DoesNotExist:
            raise AuthenticationFailed('Invalid token.')

        if not token.user.is_active:
            raise AuthenticationFailed('User inactive or deleted.')

        expiry = token.created + TOKEN_EXPIRE_DELTA
        if timezone.now() > expiry:
            # token expired — delete it and raise
            token.delete()
            raise AuthenticationFailed('Token has expired.')

        return (token.user, token)
