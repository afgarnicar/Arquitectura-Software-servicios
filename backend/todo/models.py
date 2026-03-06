from django.db import models
from django.contrib.auth.models import User
from typing import cast

# Create your models here.
class ToDo(models.Model):
    objects: models.Manager["ToDo"] = models.Manager()

    title = models.CharField(max_length=100)
    memo = models.TextField(blank=True)
    
    # Set to current time
    created = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)
    
    # User who posted
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self) -> str:
        return cast(str, self.title)
    