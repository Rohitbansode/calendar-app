from django import forms
from .models import Meeting, Task
from datetime import timedelta

class MeetingForm(forms.ModelForm):
    """Form for creating/editing meetings, includes smart conflict detection."""
    class Meta:
        model = Meeting
        widgets = {
            # Use 'datetime-local' for a modern, user-friendly input
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
        fields = ['title', 'start_time', 'end_time', 'location', 'recurrence_rule']

    def clean(self):
        """Smart Conflict Detection Logic."""
        cleaned_data = super().clean()
        start_time = cleaned_data.get("start_time")
        end_time = cleaned_data.get("end_time")
        
        # User is passed from the view's get_initial method
        user = self.initial.get('user') 
        instance = self.instance 
        
        if not user:
            # This should only happen if the user didn't set 'user' in get_initial 
            # or if the form is somehow instantiated outside a request cycle.
            raise forms.ValidationError("User context missing for conflict check.")

        if start_time and end_time and end_time <= start_time:
            raise forms.ValidationError("End time must be after start time.")

        # Query for conflicting meetings, excluding the current instance if editing
        conflicting_meetings = Meeting.objects.filter(
            user=user,
            start_time__lt=end_time,
            end_time__gt=start_time,
        )
        
        if instance and instance.pk:
            conflicting_meetings = conflicting_meetings.exclude(pk=instance.pk)

        if conflicting_meetings.exists():
            # Futuristic Feature: Suggest the next available slot
            last_conflict_end = conflicting_meetings.order_by('-end_time').first().end_time
            duration = end_time - start_time
            suggested_start = last_conflict_end + timedelta(minutes=15)
            suggested_end = suggested_start + duration
            
            suggestion_message = (
                f"Time conflict detected. A suggested time slot is: "
                f"{suggested_start.strftime('%Y-%m-%d %H:%M:%S')} to "
                f"{suggested_end.strftime('%Y-%m-%d %H:%M:%S')}."
            )
            
            raise forms.ValidationError(suggestion_message)

        return cleaned_data


class TaskForm(forms.ModelForm):
    """Form for creating/editing tasks."""
    class Meta:
        model = Task
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
        fields = ['title', 'due_date', 'priority', 'is_completed', 'estimated_duration']
