# NEU: alle schon hochgeladenen JPG-Fotos im Ordner media verkleinern (gleiche Regeln wie beim Hochladen).
# Starten mit:  python manage.py shrink_photos
# Achtung: überschreibt die Fotos. Vorher eine Kopie vom Ordner media machen.
import os

from django.conf import settings
from django.core.management.base import BaseCommand
from PIL import Image, ImageOps

from guide.images import JPEG_QUALITY, MAX_SIDE


class Command(BaseCommand):
    help = "Verkleinert alle JPG-Fotos im Ordner media auf höchstens 1600 Pixel."

    def handle(self, *args, **options):
        before = after = count = 0
        for folder, _dirs, files in os.walk(settings.MEDIA_ROOT):
            for name in files:
                if not name.lower().endswith((".jpg", ".jpeg")):
                    continue
                path = os.path.join(folder, name)
                size = os.path.getsize(path)
                try:
                    with Image.open(path) as image:
                        image = ImageOps.exif_transpose(image)
                        image.thumbnail((MAX_SIDE, MAX_SIDE))
                        image.convert("RGB").save(path, "JPEG", quality=JPEG_QUALITY, optimize=True)
                except Exception as error:
                    self.stdout.write(f"Übersprungen: {name} ({error})")
                    continue
                before += size
                after += os.path.getsize(path)
                count += 1
        mb = 1024 * 1024
        self.stdout.write(f"{count} Fotos verkleinert: {before / mb:.1f} MB -> {after / mb:.1f} MB")
