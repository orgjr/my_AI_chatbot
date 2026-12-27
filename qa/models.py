from django.db import models

from interaction.models import Interaction

# Create your models here.


class Questions_Answers(models.Model):
    question = models.TextField()
    answer = models.TextField()
    interaction = models.ForeignKey(Interaction, related_name="qa", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.question
