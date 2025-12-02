from django.views.generic import TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import redirect
from .models import Meeting, Task
from .forms import MeetingForm, TaskForm
import json

# class CalendarView(LoginRequiredMixin, TemplateView):
#     """Displays the main calendar with FullCalendar integration."""
#     template_name = 'calendar_app/calendar.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
        
#         meetings_qs = Meeting.objects.filter(user=self.request.user)
#         tasks_qs = Task.objects.filter(user=self.request.user)

#         events = []
        
#         # Meetings
#         for meeting in meetings_qs:
#             events.append({
#                 'title': f"M: {meeting.title}",
#                 'start': meeting.start_time.isoformat(),
#                 'end': meeting.end_time.isoformat(),
#                 'id': f'meeting-{meeting.pk}',
#                 'color': '#1abc9c',  # Teal for Meetings
#                 'url': reverse_lazy('meeting_update', kwargs={'pk': meeting.pk}) 
#             })

#         # Tasks (as all-day events)
#         for task in tasks_qs:
#             if task.due_date:
#                 events.append({
#                     'title': f"T: {task.title}",
#                     'start': task.due_date.isoformat(),
#                     'allDay': True,
#                     'id': f'task-{task.pk}',
#                     'color': '#3498db', # Blue for Tasks
#                     'url': reverse_lazy('task_update', kwargs={'pk': task.pk})
#                 })
        
#         context['events_json'] = json.dumps(events)
        
#         return context


# class MeetingCreateView(LoginRequiredMixin, CreateView):
#     model = Meeting
#     form_class = MeetingForm
#     template_name = 'calendar_app/meeting_form.html'
#     success_url = reverse_lazy('calendar') 

#     def get_initial(self):
#         initial = super().get_initial()
#         # Pass the requesting user to the form for conflict validation
#         initial['user'] = self.request.user
#         return initial

#     def form_valid(self, form):
#         form.instance.user = self.request.user
#         return super().form_valid(form)


# class MeetingUpdateView(LoginRequiredMixin, UpdateView):
#     model = Meeting
#     form_class = MeetingForm
#     template_name = 'calendar_app/meeting_form.html'
#     success_url = reverse_lazy('calendar')

#     def get_queryset(self):
#         # Ensure the user can only edit their own meetings
#         return Meeting.objects.filter(user=self.request.user)

#     def get_initial(self):
#         initial = super().get_initial()
#         initial['user'] = self.request.user
#         return initial


# class MeetingDeleteView(LoginRequiredMixin, DeleteView):
#     model = Meeting
#     template_name = 'calendar_app/meeting_confirm_delete.html'
#     success_url = reverse_lazy('calendar')

#     def get_queryset(self):
#         return Meeting.objects.filter(user=self.request.user)



from django.views.generic import TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy, reverse # <--- Updated to import 'reverse'
from django.shortcuts import redirect
from .models import Meeting, Task
from .forms import MeetingForm, TaskForm
import json

class CalendarView(LoginRequiredMixin, TemplateView):
    """Displays the main calendar with FullCalendar integration."""
    template_name = 'calendar_app/calendar.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Ensure only the current user's data is fetched
        meetings_qs = Meeting.objects.filter(user=self.request.user)
        tasks_qs = Task.objects.filter(user=self.request.user)

        events = []
        
        # Meetings
        for meeting in meetings_qs:
            # IMPORTANT: Use 'reverse' here instead of 'reverse_lazy' 
            # to resolve the URL immediately for JSON serialization.
            edit_url = reverse('meeting_update', kwargs={'pk': meeting.pk})
            events.append({
                'title': f"M: {meeting.title}",
                'start': meeting.start_time.isoformat(),
                'end': meeting.end_time.isoformat(),
                'id': f'meeting-{meeting.pk}',
                'color': '#1abc9c',  # Teal for Meetings
                'url': edit_url
            })

        # Tasks (as all-day events)
        for task in tasks_qs:
            if task.due_date:
                # IMPORTANT: Use 'reverse' here
                edit_url = reverse('task_update', kwargs={'pk': task.pk})
                events.append({
                    'title': f"T: {task.title}",
                    'start': task.due_date.isoformat(),
                    'allDay': True,
                    'id': f'task-{task.pk}',
                    'color': '#3498db', # Blue for Tasks
                    'url': edit_url
                })
        
        # Dump the clean list of dicts to a JSON string
        context['events_json'] = json.dumps(events)
        
        return context


class MeetingCreateView(LoginRequiredMixin, CreateView):
    model = Meeting
    form_class = MeetingForm
    template_name = 'calendar_app/meeting_form.html'
    success_url = reverse_lazy('calendar') # reverse_lazy is safe here

    def get_initial(self):
        initial = super().get_initial()
        # Pass the requesting user to the form for conflict validation
        initial['user'] = self.request.user
        return initial

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class MeetingUpdateView(LoginRequiredMixin, UpdateView):
    model = Meeting
    form_class = MeetingForm
    template_name = 'calendar_app/meeting_form.html'
    success_url = reverse_lazy('calendar')

    def get_queryset(self):
        # Ensure the user can only edit their own meetings
        return Meeting.objects.filter(user=self.request.user)

    def get_initial(self):
        initial = super().get_initial()
        initial['user'] = self.request.user
        return initial


class MeetingDeleteView(LoginRequiredMixin, DeleteView):
    model = Meeting
    template_name = 'calendar_app/meeting_confirm_delete.html'
    success_url = reverse_lazy('calendar')

    def get_queryset(self):
        return Meeting.objects.filter(user=self.request.user)


# --- Task Views (Simplified) ---

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'calendar_app/task_form.html'
    success_url = reverse_lazy('calendar')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'calendar_app/task_form.html'
    success_url = reverse_lazy('calendar')

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
        
        
class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'calendar_app/task_confirm_delete.html'
    success_url = reverse_lazy('calendar')

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


# --- Task Views (Simplified) ---

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'calendar_app/task_form.html'
    success_url = reverse_lazy('calendar')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'calendar_app/task_form.html'
    success_url = reverse_lazy('calendar')

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
        
        
class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'calendar_app/task_confirm_delete.html'
    success_url = reverse_lazy('calendar')

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

