from django.contrib import admin
import Apps.NoteApp.models



@admin.register(Apps.NoteApp.models.Note)
class Note(admin.ModelAdmin):
    list_display = ['id', 'header', 'date_time_created', 'date_time_modified', 'user__django_user__username', 'deleted']
    list_display_links = ['id', 'header', 'date_time_created', 'date_time_modified', 'user__django_user__username', 'deleted']
    list_filter = ('deleted', 'user')
    ordering = ['id']
    search_fields = ['header', 'user__django_user__username']
    search_help_text = "Поиск по заголовку и пользователю"
    