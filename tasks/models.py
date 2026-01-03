from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=200)
    # blank=True keeps this field as optional
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    # auto_now_add=True saves the date of creating the task
    created_at = models.DateTimeField(auto_now_add=True)
    # auto_now=True saves the date whenever there is change in the task
    updated_at = models.DateTimeField(auto_now=True)

    # this fn makes to display the task title in the admin panel instead of Task Object(1)
    def __str__(self):
        return self.title