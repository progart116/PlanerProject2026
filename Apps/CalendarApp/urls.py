from django.urls import path
import Apps.CalendarApp.views

app_name= "CalendarApp"

urlpatterns = [
    path('', Apps.CalendarApp.views.list_events, name="list_events"),
    path('<int:event_id>/', Apps.CalendarApp.views.show_event, name="show_event"),
    
    path('add/', Apps.CalendarApp.views.add_event, name="add_event"),
    path('add/send/', Apps.CalendarApp.views.add_event_send, name="add_event_send"),
    
    path('<int:event_id>/change/', Apps.CalendarApp.views.change_event, name="change_event"),
    path('<int:event_id>/change/send/', Apps.CalendarApp.views.change_event_send, name="change_event_send"),
    
    path('<int:event_id>/delete/', Apps.CalendarApp.views.delete_event, name="delete_event"),
    
    path('category/add/', Apps.CalendarApp.views.add_category, name="add_category"),
    path('category/add/send/', Apps.CalendarApp.views.add_category_send, name="add_category_send"),
    
    path('category/<int:category_id>/change/', Apps.CalendarApp.views.change_category, name="change_category"),
    path('category/<int:category_id>/change/send/', Apps.CalendarApp.views.change_category_send, name="change_category_send"),

    path('<int:event_id>/remind/add/', Apps.CalendarApp.views.add_remind, name="add_remind"),
    path('<int:event_id>/remind/add/send/', Apps.CalendarApp.views.add_remind_send, name="add_remind_send"),
    path('remind/<int:remind_id>/delete/', Apps.CalendarApp.views.delete_remind, name="delete_remind"),
]