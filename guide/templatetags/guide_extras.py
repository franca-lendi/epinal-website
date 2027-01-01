from django import template

register = template.Library()


@register.filter
def stars(value):
    # 3.6 -> "★★★★☆"  (gerundet auf ganze Sterne)
    if not value:
        return "☆☆☆☆☆"
    full = int(round(float(value)))
    full = max(0, min(5, full))
    return "★" * full + "☆" * (5 - full)

@register.simple_tag
def nav_categories():
    # Hauptkategorien für die Aufklappliste bei «Aktivitäten» in der Navigation.
    # Ein Template-Tag, weil die Navigation in base.html auf jeder Seite ist:
    # so muss nicht jede View die Kategorien einzeln mitgeben.
    # Gleiche Reihenfolge wie im Filter, Vorschläge erst nach der Freigabe.
    from ..models import Category
    return list(Category.objects.filter(parent__isnull=True, approved=True).order_by("position", "name"))
