"""
Zählt, was der Admin noch prüfen muss (Zahl beim Link «Prüfen»).
Ein Context Processor gibt jedem Template diese Variablen mit, dann muss nicht jede View das einzeln machen.
(eingetragen in settings.py unter TEMPLATES)
"""
from .models import Activity, Category, Notification, Report


def moderation(request):
    user = getattr(request, "user", None)
    if not (user and user.is_staff):
        return {}  # alle anderen brauchen das nicht
    activities = Activity.objects.filter(status__in=["pending", "review"]).count()
    suggestions = Category.objects.filter(approved=False).count()
    reports = Report.objects.filter(status="open", activity__status="published").count()  # Fehler und Meldungen
    return {"moderation_count": activities + suggestions + reports}


def notifications(request):
    # Zahl der ungelesenen Mitteilungen bei der Glocke
    user = getattr(request, "user", None)
    if not (user and user.is_authenticated):
        return {}
    return {"unread_notifications": Notification.objects.filter(user=user, read=False).count()}
