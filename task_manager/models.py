from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Task(models.Model):
    Status_choices = [
        ("todo", "To Do"),
        ("in_progress", "In_Progress"),
        ("done", "Done")
    ]    

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tasks")
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=30,choices=Status_choices, default="todo")
    deadline = models.DateField(null=True,blank=True)

    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)


    def __str__(self):
        return self.title
    
    

