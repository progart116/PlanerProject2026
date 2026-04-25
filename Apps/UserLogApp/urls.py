import Apps.UserLogApp.views
import django.urls

app_name= "UserLogApp"

urlpatterns = [
    django.urls.path('', Apps.UserLogApp.views.profile, name="profile"),

    django.urls.path('login/', Apps.UserLogApp.views.login, name="login"),
    django.urls.path('login/send/', Apps.UserLogApp.views.login_post, name="login_post"),
    django.urls.path('logout/', Apps.UserLogApp.views.logout, name="logout"),

    django.urls.path('register/', Apps.UserLogApp.views.register, name="register"),
    django.urls.path('register/send/', Apps.UserLogApp.views.register_post, name="register_post"),

    django.urls.path('change/data/', Apps.UserLogApp.views.change_data, name="change_data"),
    django.urls.path('change/password/', Apps.UserLogApp.views.change_password, name="change_password"),
]