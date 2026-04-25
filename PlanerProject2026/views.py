import django.contrib.auth.decorators
import Apps.UserLogApp.models
import django.shortcuts

@django.contrib.auth.decorators.login_required
def main_page(request):
    try:
        user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                    application="PlanerProject2026", 
                                                    method="views.main_page",
                                                    log_data="Открыта главная страница",
                                                    user=user)
        return django.shortcuts.render(request, "Common/main.html", { "user": user })
    except Exception as ex: return django.shortcuts.render(request, "Common/500.html", { "error": str(ex) }, status=500)