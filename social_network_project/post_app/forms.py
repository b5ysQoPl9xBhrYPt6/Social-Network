from io import BytesIO
from pickletools import optimize

from django.db import transaction

from .models import *
from django import forms
from django.core.files.base import ContentFile

from PIL import Image

COMPRESSION_LIMIT = 5 * 1024 * 1024

class PostForm(forms.ModelForm):
    def __init__(self, author = None, *args, **kw):
        super().__init__(*args, **kw)
        self.author = author

    tags = forms.ModelMultipleChoiceField(queryset=Tag.objects.all(), required=False)
    new_tags = forms.CharField(required=False)
    links = forms.CharField(required=False)
    images = forms.ImageField(required=False)

    class Meta:
        model = Post
        fields = ["title", "topic", "content"]
    
    def clean_new_tags(self):
        result = []
        for tag in self.data.getlist("new_tags"):
            tag = tag.strip()
            if len(tag) > 31:
                raise forms.ValidationError("Тег не може бути довше 31-го символа")
            if tag not in result:
                result.append(tag)
        return result

    def clean_links(self):
        result = []
        for link in self.data.getlist("links"):
            link = link.strip()
            if link:
                result.append(forms.URLField().clean(link))
        return result

    def clean_images(self):
        files = self.files.getlist("images")
        if len(files) > 10:
            raise forms.ValidationError("Кількість зображень має бути меньше 10")
        for image in files:
            forms.ImageField().clean(image)
            image.seek(0)
        return files

    @transaction.atomic
    def save(self, commit = True):
        post: Post = super().save(commit = False)
        post.author = self.author
        post.save()

        post.tags.set(self.cleaned_data['tags'])
        for tag_name in self.cleaned_data['new_tags']:
            tag = Tag.objects.get_or_create(name = tag_name)[0]
            post.tags.add(tag)

        for url in self.cleaned_data['links']:
            link = PostLink.objects.create(post = post, url = url)

        for image in self.cleaned_data['images']:
            PostImage.objects.create(
                post = post,
                original_image = image,
                compressed_image = self.compress_image(image)
            )

    def compress_image(self, photo):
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