"""
Login mit Benutzername oder E-Mail.

Django prüft normalerweise nur den Benutzernamen. Hier wird zuerst geschaut ob ein @ drin ist,
dann sucht es die Person über die E-Mail. Das Passwort prüft Django ganz normal als Hash.
"""
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.models import User


class EmailOrUsernameBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if username and "@" in username:
            user = User.objects.filter(email__iexact=username.strip()).order_by("id").first()
            if user is None:
                User().set_password(password)  # auch ohne Konto gleich lange rechnen, damit man nicht herausfinden kann welche Mails es gibt
                return None
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
            return None
        # kein @ = normaler Login
        return super().authenticate(request, username=username, password=password, **kwargs)
