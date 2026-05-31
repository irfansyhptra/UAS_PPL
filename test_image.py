import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from blog.models import Article
from django.core.files.uploadedfile import SimpleUploadedFile

# Create a tiny 1x1 image
img_content = b'\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x80\x00\x00\xff\xff\xff\x00\x00\x00\x21\xf9\x04\x01\x00\x00\x00\x00\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02\x44\x01\x00\x3b'
img = SimpleUploadedFile('test.gif', img_content, content_type='image/gif')

article = Article.objects.first()
article.image = img
article.save()
print(f"Image saved to: {article.image.path}")
print(f"Image URL: {article.image.url}")
