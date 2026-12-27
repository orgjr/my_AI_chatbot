from uuid import uuid4

from django.db import models

from chat.models import Chat

# Create your models here.


class Workspace(models.Model):
    uuid = models.UUIDField(default=uuid4, editable=False, primary_key=True)
    name = models.CharField(max_length=50)
    chat = models.ForeignKey(Chat, related_name="workspace", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name
