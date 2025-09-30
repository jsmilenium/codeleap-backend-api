from django.core.management.base import BaseCommand
from posts.models import Post


class Command(BaseCommand):
    help = 'Seeds the database with sample posts'

    def handle(self, *args, **kwargs):
        # Clear existing posts (optional)
        self.stdout.write('Clearing existing posts...')
        Post.objects.all().delete()

        # Create sample posts
        self.stdout.write('Creating sample posts...')

        posts_data = [
            {
                'username': 'john_doe',
                'title': 'Welcome to CodeLeap Network!',
                'content': 'This is my first post on CodeLeap. Excited to be part of this amazing community where developers can share their thoughts and ideas!'
            },
            {
                'username': 'jane_smith',
                'title': 'Why I Love Django REST Framework',
                'content': 'Django REST Framework makes building APIs incredibly simple and elegant. The serializers are powerful, the viewsets are intuitive, and the browsable API is just perfect for development and testing.'
            },
            {
                'username': 'code_master',
                'title': 'Docker Best Practices for Django',
                'content': 'When containerizing Django applications, always remember to use multi-stage builds, keep your images slim, use environment variables for configuration, and never hardcode secrets in your Dockerfile!'
            },
        ]

        for post_data in posts_data:
            post = Post.objects.create(**post_data)
            self.stdout.write(
                self.style.SUCCESS(f'Created post: "{post.title}" by {post.username}')
            )

        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully seeded {len(posts_data)} posts!'))