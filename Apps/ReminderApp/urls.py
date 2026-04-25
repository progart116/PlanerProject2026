from django.urls import path
import Apps.ReminderApp.views

app_name= "ReminderApp"

urlpatterns = [
    path('', Apps.ReminderApp.views.list, name="list"),
    path('add/', Apps.ReminderApp.views.add, name="add"),
    path('add/send/', Apps.ReminderApp.views.add_send, name="add_send"),
]