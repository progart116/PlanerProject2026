from django.contrib import admin
from django.urls import path
import PlanerProject2026.views
import django.urls
import PlanerProject2026.settings
import django.conf.urls.static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', PlanerProject2026.views.main_page, name="main_page"),
    path('user/', django.urls.include("Apps.UserLogApp.urls")),
    path('notes/', django.urls.include("Apps.NoteApp.urls")),
    path('calendar/', django.urls.include("Apps.CalendarApp.urls")),
    path('finance/', django.urls.include("Apps.FinanceApp.urls")),
    path('reminder/', django.urls.include("Apps.ReminderApp.urls")),
]

urlpatterns += django.conf.urls.static.static(PlanerProject2026.settings.MEDIA_URL, document_root=PlanerProject2026.settings.MEDIA_ROOT)
urlpatterns += django.conf.urls.static.static(PlanerProject2026.settings.STATIC_URL, document_root=PlanerProject2026.settings.STATICFILES_DIRS[0])