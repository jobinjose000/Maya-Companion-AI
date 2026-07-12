from django.db import models
from django.contrib.auth.models import User


class ChatMessage(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    sender = models.CharField(max_length=10)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)