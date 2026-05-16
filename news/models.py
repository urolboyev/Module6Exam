from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import CASCADE


class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    is_published = models.BooleanField()
    views = models.IntegerField(db_default=0)
    author_id = models.ForeignKey(CustomUser, on_delete=CASCADE, related_name='posts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

class Comment(models.Model):
    content = models.TextField()
    author_id = models.ForeignKey(CustomUser, on_delete=CASCADE)
    post_id = models.ForeignKey(Post, on_delete=CASCADE, related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)

