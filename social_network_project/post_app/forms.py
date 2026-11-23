from .models import *
from django import forms

# COMPRESS_MAX_LIMIT = 5 * 1024 * 1024

# class PostForm(forms.ModelForm):
#     def __init__(self, author = None, *args, **kw):
#         super().__init__(*args, **kw)
#         self.author = author

#     tags = forms.ModelMultipleChoiceField(queryset=Tag.objects.all(), required=False)
#     new_tags = forms.CharField(required=False)
#     links = forms.CharField(required=False)
#     images = forms.ImageField(required=False)

#     class Meta:
#         model = Post
#         fields = ["title", "topic", "content"]
    
#     def clean_new_tags(self):
#         result = []
#         for tag in self.data.getlist("new_tags"):
#             tag = tag.strip()
#             if len(tag) > 31:
#                 raise forms.ValidationError("Тег не може бути довше 31-го символа")
#             if tag not in result:
#                 result.append(tag)
