from django.urls import path

from . import views

from django.contrib.auth.views import LogoutView

urlpatterns = [

    path("", views.activities, name="home"),
    path("robots.txt", views.robots),
    path("sitemap.xml", views.sitemap),

    path("activities/", views.activities, name="activities"),

    # fürs Formular: gibt es an dem Ort schon etwas?
    path("activities/nearby/", views.nearby_activities, name="nearby_activities"),

    # Detailseite und was man dort machen kann
    path("activities/<int:pk>/", views.activity_detail, name="activity_detail"),
    path("activities/<int:pk>-<slug:slug>/", views.activity_detail, name="activity_slug"),

    path("activities/<int:pk>/review/", views.review_activity, name="review_activity"),

    path("activities/<int:pk>/photos/", views.add_photos, name="add_photos"),

    path("photos/<int:pk>/delete/", views.delete_photo, name="delete_photo"),

    path("activities/<int:pk>/report/", views.report_activity, {"kind": "report"}, name="report_activity"),

    path("activities/<int:pk>/error/", views.report_activity, {"kind": "error"}, name="report_error"),
    path("activities/<int:pk>/hours/", views.report_activity, {"kind": "hours"}, name="suggest_hours"),

    # Bearbeiten und Löschen
    path("activities/<int:pk>/edit/", views.add_activity, name="edit_activity"),

    path("activities/<int:pk>/delete/", views.delete_activity, name="delete_activity"),

    # Prüfen und Freigeben (nur Admin)
    path("moderation/", views.moderation, name="moderation"),
    path("activities/<int:pk>/approve/", views.approve_activity, name="approve_activity"),
    path("categories/<int:pk>/approve/", views.approve_category, name="approve_category"),
    path("reports/<int:pk>/done/", views.resolve_report, name="resolve_report"),
    # Zurückschicken und Verwerfen
    path("activities/<int:pk>/return/", views.return_activity, name="return_activity"),
    path("reports/<int:pk>/return/", views.return_report, name="return_report"),
    path("categories/<int:pk>/reject/", views.reject_category, name="reject_category"),

    # Mein Profil
    path("profile/", views.profile, name="profile"),

    # Mitteilungen (Glocke)
    path("notifications/", views.notifications, name="notifications"),

    path("favorites/", views.favorites, name="favorites"),

    # Herz: Favorit hinzufügen oder entfernen
    path("activities/<int:pk>/favorite/", views.toggle_favorite, name="toggle_favorite"),

    # Deine Uploads
    path("uploads/", views.my_uploads, name="my_uploads"),

    path("add/", views.add_activity, name="add_activity"),

    # Über mich und Kontakt
    path("about/", views.about, name="about"),

    path("about/edit/", views.about_edit, name="about_edit"),

    path("contact/", views.contact, name="contact"),

    path("register/", views.register, name="register"),

    path("accounts/login/", views.login_view, name="login"),

    path("accounts/logout/", LogoutView.as_view(), name="logout"),

]
