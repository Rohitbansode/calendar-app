from django.urls import path
from .views import (
    CalendarView, 
    MeetingCreateView, MeetingUpdateView, MeetingDeleteView,
    TaskCreateView, TaskUpdateView, TaskDeleteView,
)

urlpatterns = [
    # Calendar Home
    path('', CalendarView.as_view(), name='calendar'), 
    
    # Meeting URLs
    path('meetings/new/', MeetingCreateView.as_view(), name='meeting_create'),
    path('meetings/<int:pk>/edit/', MeetingUpdateView.as_view(), name='meeting_update'),
    path('meetings/<int:pk>/delete/', MeetingDeleteView.as_view(), name='meeting_delete'),

    # Task URLs
    path('tasks/new/', TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/edit/', TaskUpdateView.as_view(), name='task_update'),
    path('tasks/<int:pk>/delete/', TaskDeleteView.as_view(), name='task_delete'),
]
