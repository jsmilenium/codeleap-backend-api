from django.db import models


class Post(models.Model):
    """
    Post model for CodeLeap network.

    Fields:
    - id: Auto-incremented primary key (automatically created by Django)
    - username: String field, required, represents the author of the post
    - title: String field, required, the post title
    - content: String field, required, the post content/body
    - created_datetime: DateTime field, auto-generated on creation, immutable
    """
    username = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_datetime = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_datetime']  # Most recent posts first

    def __str__(self):
        return f"{self.title} by {self.username}"