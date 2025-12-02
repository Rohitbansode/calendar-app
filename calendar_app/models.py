from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import datetime

# --- Choices ---
PRIORITY_CHOICES = [
    ('low', 'Low'),
    ('medium', 'Medium'),
    ('high', 'High'),
]

class Meeting(models.Model):
    """Represents a scheduled meeting with a defined start and end time."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meetings')
    title = models.CharField(max_length=200)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    location = models.CharField(max_length=100, blank=True, null=True)
    
    # Stores RRule strings for recurring meetings (future proofing)
    recurrence_rule = models.CharField(max_length=255, blank=True, default='') 
    
    def clean(self):
        if self.end_time and self.start_time and self.end_time <= self.start_time:
            raise ValidationError('End time must be after start time.')
        
    def __str__(self):
        return f"Meeting: {self.title}"


class Task(models.Model):
    """Represents a non-time-specific task with a due date."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    due_date = models.DateField(blank=True, null=True)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    is_completed = models.BooleanField(default=False)
    
    # Estimated duration, for future ML/scheduling logic
    estimated_duration = models.DurationField(blank=True, null=True)

    def __str__(self):
        return f"Task: {self.title}"
