from django.shortcuts import render
import django.contrib.auth.decorators
import django.views.decorators.http
import Apps.ReminderApp.models
import Apps.ReminderApp.forms
import Apps.UserLogApp.models
import django.http
import django.urls



@django.contrib.auth.decorators.login_required
def list(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        reminds = Apps.ReminderApp.models.Reminder.objects.order_by("date_time").filter(user=current_user)

        context = {
            "reminds": reminds,
        }
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="ReminderApp", 
                                                  method="views.list",
                                                  log_data="Открыта страница напоминаний",
                                                  user=current_user)
        return render(request, "ReminderApp/list.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="ReminderApp", 
                                                  method="views.list",
                                                  log_data=f"Ошибка открытия страницы напоминаний: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def add(request, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        context = { 
            "form": Apps.ReminderApp.forms.AddReminderForm(), 
            "error_message": error_message,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="ReminderApp", 
                                                  method="views.add",
                                                  log_data=f"Открыта страница добавления напоминания",
                                                  user=current_user)
        return render(request, "ReminderApp/add.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="ReminderApp", 
                                                  method="views.add",
                                                  log_data=f"Ошибка открытия страницы добавления напоминания: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def add_send(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        
        form = Apps.ReminderApp.forms.AddReminderForm(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")

        new_remind = Apps.ReminderApp.models.Reminder()
        new_remind.name = form.cleaned_data["name"]
        new_remind.date_time = form.cleaned_data["date_time"]
        new_remind.user = current_user
        new_remind.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="ReminderApp", 
                                                  method="views.add_send",
                                                  log_data=f"Добавлено новое напоминание",
                                                  user=current_user)
        
        return django.http.HttpResponseRedirect(django.urls.reverse("ReminderApp:list"))

    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="ReminderApp", 
                                                  method="views.add_send",
                                                  log_data=f"Ошибка добавления напоминания: {str(ex)}",
                                                  user=current_user)
        return add(request, f"Ошибка: {str(ex)}")


