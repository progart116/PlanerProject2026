from django.contrib import admin
import Apps.CalendarApp.models



@admin.register(Apps.CalendarApp.models.Category)
class Category(admin.ModelAdmin):
    list_display = ['id', 'category_name', 'category_owner__django_user__username']
    list_display_links = ['id', 'category_name', 'category_owner__django_user__username']
    list_filter = ('category_owner',)
    ordering = ['id']
    search_fields = ['category_name']
    search_help_text = "Поиск по календарям"



@admin.register(Apps.CalendarApp.models.Event)
class Event(admin.ModelAdmin):
    list_display = ['id', 'name_event', 'category__category_name', 'date_time_begin', 'date_time_end', 'is_public']
    list_display_links = ['id', 'name_event', 'category__category_name', 'date_time_begin', 'date_time_end', 'is_public']
    list_filter = ('category', 'is_public')
    ordering = ['id']
    search_fields = ['name_event']
    search_help_text = "Поиск по наименованиям событий"
    readonly_fields = ['date_time_created', 'date_time_changed']



@admin.register(Apps.CalendarApp.models.Remind)
class Remind(admin.ModelAdmin):
    list_display = ['id', 'event__name_event', 'date_time_remind', 'user_remind__django_user__username', 'user_remind__email']
    list_display_links = ['id', 'event__name_event', 'date_time_remind', 'user_remind__django_user__username', 'user_remind__email']
    list_filter = ('user_remind',)
    ordering = ['id']


