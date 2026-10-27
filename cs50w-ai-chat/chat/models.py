from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class User(AbstractUser):
    first_name = models.CharField(max_length=128, blank=True, null=True)
    last_name = models.CharField(max_length=128, blank=True, null=True)


class ChatLog(models.Model):
    """
    Model to store the conversation history
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_logs')
    timestamp = models.DateTimeField(auto_now_add=True)
    query = models.TextField()
    response = models.TextField()
    personality_option = models.ForeignKey('PersonalityOption', on_delete=models.SET_NULL, null=True)


class PersonalityOption(models.Model):
    """
    This model represents the extra options available in the personality selection menu.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, related_name='personality_options')
    name = models.CharField(max_length=128)
    behavior = models.TextField()  # The behavior of the personality
    temperature = models.FloatField(
        default=0.5,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(1)
        ]
    )
    personality = models.CharField(max_length=64)