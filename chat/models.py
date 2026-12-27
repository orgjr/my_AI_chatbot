from uuid import uuid4

from django.db import models

from user.models import User

# Create your models here.


class Chat(models.Model):
    uuid = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    user = models.OneToOneField(User, related_name="chat", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"user: {self.user}"
