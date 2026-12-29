from django.db import transaction

from .models import *
from django import forms
from .utils.compress_image import *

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
            if len(tag) > 30:
                raise forms.ValidationError("Тег не може бути довше 30-и символів")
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
                compressed_image = compress_image(image)
            )
