from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Note(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notes'
    )
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True, null=True)  # Allow empty notes
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Optional fields (add if you want features)
    is_pinned = models.BooleanField(default=False)  # Pin important notes
    category = models.CharField(max_length=100, blank=True, null=True)
    # Comma-separated or JSONField
    tags = models.CharField(max_length=500, blank=True)
    is_private = models.BooleanField(default=False)  # Only owner sees it
    # e.g., #FF0000 for hex color
    color = models.CharField(max_length=7, blank=True)

    class Meta:
        ordering = ['-updated_at']  # Newest first

    def __str__(self):
        return self.title or "Untitled Note"

    # Optional: Soft delete or archive later
    is_archived = models.BooleanField(default=False)
