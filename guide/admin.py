from django.contrib import admin
from .models import (Category, Location, Activity, ActivityImage, Rating, Report, Favorite, SiteInfo,
                     ContactMessage, BusStop, Notification)

for m in (Location, ActivityImage, Rating, Report, Favorite, SiteInfo, Notification):
    admin.site.register(m)


# neue Aktivitäten warten zuerst auf Freigabe
# im Admin nach Status filtern, anhäkeln und «Freigeben» wählen
@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "user", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "description")
    actions = ["approve"]

    @admin.action(description="Freigeben (veröffentlichen)")
    def approve(self, request, queryset):
        count = queryset.update(status="published")
        self.message_user(request, f"{count} Aktivität(en) freigegeben.")


# die Reihenfolge der Kategorien kann man direkt in der Liste ändern
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", "position", "approved")
    list_editable = ("position", "approved")   # Vorschlag freigeben = anhäkeln und speichern
    list_filter = ("approved", "parent")


# Bushaltestellen (kommen über den Befehl import_bus_stops)
@admin.register(BusStop)
class BusStopAdmin(admin.ModelAdmin):
    list_display = ("name", "line_names")
    search_fields = ("name",)

    @admin.display(description="Linien")
    def line_names(self, stop):
        return ", ".join(line["name"] for line in stop.lines)


# bei Kontaktnachrichten gibt es einen Knopf «Antworten», der öffnet das Mailprogramm
# mit Adresse, Betreff und der Nachricht schon drin, danach gilt sie als gelesen
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("created_at", "name", "email", "topic", "is_read", "reply_link")
    list_filter = ("is_read", "topic")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "message")
    readonly_fields = ("reply_link",)

    @admin.display(description="Antworten")
    def reply_link(self, message):
        from urllib.parse import quote
        from django.utils.html import format_html
        subject = f"Re: {message.get_topic_display()} (Épinal à la carte)"
        quoted = "\n".join("> " + line for line in message.message.splitlines())
        body = f"Hallo {message.name}\n\n\n\n---\nDeine Nachricht vom {message.created_at:%d.%m.%Y}:\n{quoted}"
        url = f"mailto:{message.email}?subject={quote(subject)}&body={quote(body)}"
        return format_html('<a class="button" href="{}">Antworten</a>', url)
