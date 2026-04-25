from django.contrib import admin
import Apps.ReminderApp.models

@admin.register(Apps.ReminderApp.models.Reminder)
class Reminder(admin.ModelAdmin):
    list_display = ['id', 'user__django_user__username', 'name', 'date_time']
    list_display_links = ['id', 'user__django_user__username', 'name', 'date_time']
    list_filter = ('user',)
    ordering = ['user', 'date_time']
    search_fields = ['name']
    search_help_text = "Поиск по названию напоминания"
