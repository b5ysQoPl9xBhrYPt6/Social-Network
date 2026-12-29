from PIL import Image
from django.core.files.base import ContentFile
from io import BytesIO

COMPRESSION_LIMIT = 5 * 1024 * 1024

def compress_image(photo):
    photo.seek(0)
    image = Image.open(photo)
    image = image.convert("RGB")
    quality = 85
    width, height = image.size
    while True:
        buffer = BytesIO()
        image.save(buffer, format = "JPEG", quality = quality, optimize = True)
        if buffer.tell() < COMPRESSION_LIMIT:
            break

        if quality > 40:
            quality -= 10
        else:
            if width <= 1 or height <= 1:
                break

            width = int(width * 0.9)
            height = int(height * 0.9)
            image = image.resize((width, height), Image.Resampling.LANCZOS)

    photo.seek(0)

    image_name = f"compressed_{photo.name.rsplit('.', 1)[0]}.jpg"
    return ContentFile(buffer.getvalue(), name=image_name)