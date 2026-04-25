from django.contrib import admin
import Apps.FinanceApp.models



@admin.register(Apps.FinanceApp.models.Book)
class Book(admin.ModelAdmin):
    list_display = ['id', 'user__django_user__username', 'date', 'time', 'is_deposit', 'amount', 'balance', 'reason']
    list_display_links = ['id', 'user__django_user__username', 'date', 'time', 'is_deposit', 'amount', 'balance', 'reason']
    list_filter = ('is_deposit', 'user')
    ordering = ['user', 'date', 'time']
    search_fields = ['reason']
    search_help_text = "Поиск по основанию"





