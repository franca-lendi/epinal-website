# NEU: Fotos beim Hochladen verkleinern.
# Handyfotos sind oft 3 bis 5 MB gross. Für die Website reichen 1600 Pixel an der längsten Seite,
# dann ist ein Foto meistens nur noch 200 bis 400 KB gross. Das spart Speicherplatz auf dem Server
# und die Seiten laden schneller. Ausserdem werden die EXIF-Daten entfernt, darin steht bei
# Handyfotos oft der genaue Ort, an dem das Foto gemacht wurde (Datenschutz).
import io
import os

from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image, ImageOps

MAX_SIDE = 1600
JPEG_QUALITY = 85


def shrink(uploaded):
    try:
        uploaded.seek(0)
        image = Image.open(uploaded)
        if getattr(image, "is_animated", False):
            uploaded.seek(0)
            return uploaded  # animierte GIFs so lassen
        image = ImageOps.exif_transpose(image)  # Handyfotos richtig drehen, bevor EXIF wegfällt
        image.thumbnail((MAX_SIDE, MAX_SIDE))
        buffer = io.BytesIO()
        base = os.path.splitext(os.path.basename(uploaded.name))[0]
        has_alpha = image.mode in ("RGBA", "LA") or (image.mode == "P" and "transparency" in image.info)
        if has_alpha:
            image.save(buffer, "PNG", optimize=True)  # durchsichtige Bilder bleiben PNG
            return SimpleUploadedFile(base + ".png", buffer.getvalue(), content_type="image/png")
        image.convert("RGB").save(buffer, "JPEG", quality=JPEG_QUALITY, optimize=True)
        return SimpleUploadedFile(base + ".jpg", buffer.getvalue(), content_type="image/jpeg")
    except Exception:
        uploaded.seek(0)
        return uploaded  # im Zweifel das Original behalten
