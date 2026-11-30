from django.db import models
from user_app.models import User

class Tag(models.Model):
    name = models.CharField(max_length = 30)

    def __str__(self) -> str:
        return f"<Tag('{self.name}')>"

class Post(models.Model):
    title = models.CharField(max_length = 255)
    topic = models.CharField(max_length = 255)
    content = models.TextField()
    tags = models.ManyToManyField(Tag, related_name = "posts")
    author = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "posts")

    def __str__(self) -> str:
        return f"<Post('{self.title}', author={self.author})>"

class PostLink(models.Model):
    url = models.URLField()
    post = models.ForeignKey(Post, on_delete = models.CASCADE, related_name = "links")

    def __str__(self) -> str:
        return f"<PostLink('{self.url})>"

class PostImage(models.Model):
    original_image = models.ImageField(upload_to = "posts/original_images", blank = True, null = True)
    compressed_image = models.ImageField(upload_to = "posts/compressed_images", blank = True, null = True)
    post = models.ForeignKey(Post, on_delete = models.CASCADE, related_name = "images")

    def __str__(self) -> str:
        return f"<PostImage(for_post='{self.post.title}')>"
    