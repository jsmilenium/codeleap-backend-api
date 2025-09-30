from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Post
from .serializers import PostSerializer, PostUpdateSerializer


class PostViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Post CRUD operations.

    Endpoints:
    - POST /api/posts/ : Create a new post
    - GET /api/posts/ : List all posts
    - PATCH /api/posts/{id}/ : Update a post (title and/or content only)
    - DELETE /api/posts/{id}/ : Delete a post
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def get_serializer_class(self):
        """
        Use PostUpdateSerializer for partial updates (PATCH).
        """
        if self.action == 'partial_update':
            return PostUpdateSerializer
        return PostSerializer

    def create(self, request, *args, **kwargs):
        """
        Create a new post.

        Required fields: username, title, content
        Returns: Created post with id and created_datetime
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def list(self, request, *args, **kwargs):
        """
        List all posts.

        Returns: Array of post objects with all fields
        """
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        """
        Partially update a post (PATCH).

        Allowed fields: title, content
        Cannot update: id, username, created_datetime
        Returns: Updated post object
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        # Return full post data after update
        full_serializer = PostSerializer(instance)
        return Response(full_serializer.data)

    def destroy(self, request, *args, **kwargs):
        """
        Delete a post.

        Returns: 204 No Content on success
        """
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)