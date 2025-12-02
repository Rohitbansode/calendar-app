from django.contrib import admin
from .models import Meeting, Task

@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'start_time', 'end_time', 'location')
    list_filter = ('user', 'start_time')
    search_fields = ('title', 'location')

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'due_date', 'priority', 'is_completed')
    list_filter = ('user', 'priority', 'is_completed')
    search_fields = ('title',)
    list_editable = ('is_completed',)
