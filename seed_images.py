import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from blog.models import Article
from django.core.files.uploadedfile import SimpleUploadedFile

# Buat dummy image sederhana (warna biru) dengan Pillow
from PIL import Image
import io

img = Image.new('RGB', (800, 400), color = (73, 109, 137))
img_io = io.BytesIO()
img.save(img_io, format='JPEG')
img_file = SimpleUploadedFile("dummy_banner.jpg", img_io.getvalue(), content_type="image/jpeg")

print("Menambahkan dummy image ke semua artikel...")
for i, article in enumerate(Article.objects.all()):
    # Re-create the file object for each article so it saves properly
    img_io.seek(0)
    article.image.save(f"dummy_banner_{i}.jpg", SimpleUploadedFile(f"dummy_{i}.jpg", img_io.getvalue(), content_type="image/jpeg"), save=True)

print("Selesai! Cek website, semua artikel sekarang sudah punya gambar.")
