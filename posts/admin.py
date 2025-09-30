from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """
    Admin interface for Post model.
    """
    list_display = ['id', 'username', 'title', 'created_datetime']
    list_filter = ['created_datetime', 'username']
    search_fields = ['username', 'title', 'content']
    readonly_fields = ['created_datetime']
    ordering = ['-created_datetime']