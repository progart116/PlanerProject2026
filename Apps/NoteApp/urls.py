from django.urls import path
import Apps.NoteApp.views

app_name= "NoteApp"

urlpatterns = [
    path('', Apps.NoteApp.views.list_notes, name="list_notes"),
    path('add/', Apps.NoteApp.views.add_note, name="add_note"),
    path('add/send/', Apps.NoteApp.views.add_note_send, name="add_note_send"),
    path('<int:note_id>/', Apps.NoteApp.views.show_note, name="show_note"),
    path('<int:note_id>/save/', Apps.NoteApp.views.save_note, name="save_note"),
    path('<int:note_id>/delete/', Apps.NoteApp.views.delete_note, name="delete_note"),   
]