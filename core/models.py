import uuid
from django.db import models
from posts.models import Post

# Create your models here.
class SlugHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="slug_history")
    old_slug = models.SlugField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'SlugHistory'
        verbose_name_plural = 'SlugHistory'