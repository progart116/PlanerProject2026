from django.shortcuts import render
import django.contrib.auth.decorators
import django.views.decorators.http
import django.http
import Apps.UserLogApp.models
import Apps.CalendarApp.models
import django.urls
import Apps.CalendarApp.forms
import django.db.models
import datetime



@django.contrib.auth.decorators.login_required
def list_events(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        events = Apps.CalendarApp.models.Event.objects.order_by("id").filter(django.db.models.Q(category__category_owner=current_user) | django.db.models.Q(is_public=True))
        categories = Apps.CalendarApp.models.Category.objects.order_by("id").filter(category_owner=current_user)
        log_data = "Открыт список событий календаря"
        
        filter_day = request.GET.get("day", None)
        filter_month = request.GET.get("month", None)
        filter_year = request.GET.get("year", None)
        if (not filter_day is None and not filter_month is None and not filter_year is None):
            filter_date = datetime.date(int(filter_year), int(filter_month), int(filter_day))
            events = events.filter(date_time_begin__date__lte=filter_date).filter(date_time_end__date__gte=filter_date)
        
        context = {
            "events": events,
            "categories": categories,
        }
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.list_events",
                                                  log_data=log_data,
                                                  user=current_user)
        return render(request, "CalendarApp/list.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.list_events",
                                                  log_data=f"Ошибка открытия списка событий календаря: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def add_event(request, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        context = { 
            "form": Apps.CalendarApp.forms.AddEventForm(login=current_user.django_user.username), 
            "error_message": error_message,
            "login": current_user.django_user.username,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_event",
                                                  log_data=f"Открыта страница создания события",
                                                  user=current_user)
        return render(request, "CalendarApp/add_event.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_event",
                                                  log_data=f"Ошибка открытия страницы создания события: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def add_event_send(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        
        form = Apps.CalendarApp.forms.AddEventForm(request.POST, request.FILES, login=current_user.django_user.username)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")

        new_event = Apps.CalendarApp.models.Event()
        new_event.category = Apps.CalendarApp.models.Category.objects.get(id=int(form.cleaned_data["category"]))
        new_event.name_event = form.cleaned_data["name_event"]
        new_event.description_event = form.cleaned_data["description_event"]
        new_event.date_time_begin = form.cleaned_data["date_time_begin"]
        new_event.date_time_end = form.cleaned_data["date_time_end"]
        new_event.place = form.cleaned_data["place"]
        new_event.is_public = form.cleaned_data["is_public"]
        new_event.attach_file = request.FILES.get("attach_file", None)
        new_event.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_event_send",
                                                  log_data=f"Добавлено новое событие",
                                                  user=current_user)
        
        return django.http.HttpResponseRedirect(django.urls.reverse("CalendarApp:list_events"))

    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_event_send",
                                                  log_data=f"Ошибка создания события: {str(ex)}",
                                                  user=current_user)
        return add_event(request, f"Ошибка: {str(ex)}")



@django.contrib.auth.decorators.login_required
def delete_event(request, event_id):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Event.objects.filter(id=event_id).exists(): raise Exception("Событие не существует")
        current_event = Apps.CalendarApp.models.Event.objects.get(id=event_id)
        if current_event.category.category_owner != current_user: return render(request, "Common/403.html")
        if Apps.CalendarApp.models.Remind.objects.filter(event=current_event).exists(): raise Exception("Невозможно удалить событие, у которого есть напоминания. Сначала удлаите все напоминания")

        current_event.delete()
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.delete_event",
                                                  log_data=f"Удалено событие №{event_id}",
                                                  user=current_user)
        return django.http.HttpResponseRedirect(django.urls.reverse('CalendarApp:list_events'))
        
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.delete_event",
                                                  log_data=f"Ошибка удаления события №{event_id}: {str(ex)}",
                                                  user=current_user)
        return show_event(request, event_id, f"Ошибка: {str(ex)}")



@django.contrib.auth.decorators.login_required
def show_event(request, event_id, error_message="", success_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Event.objects.filter(id=event_id).exists(): raise Exception("Событие не существует")
        current_event = Apps.CalendarApp.models.Event.objects.get(id=event_id)
        if current_event.category.category_owner != current_user and not current_event.is_public: return render(request, "Common/403.html")
        
        context = {
            "event": current_event,
            "reminds": Apps.CalendarApp.models.Remind.objects.order_by("date_time_remind").filter(event=current_event),
            "error_message": error_message,
            "success_message": success_message,
        }
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.show_event",
                                                  log_data=f"Открыто событие №{current_event.id}",
                                                  user=current_user)
        return render(request, "CalendarApp/event.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.show_event",
                                                  log_data=f"Ошибка открытия события №{event_id}: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def change_event(request, event_id, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Event.objects.filter(id=event_id).exists(): raise Exception("Событие не существует")
        current_event = Apps.CalendarApp.models.Event.objects.get(id=event_id)
        if current_event.category.category_owner != current_user: return render(request, "Common/403.html")
        categories = Apps.CalendarApp.models.Category.objects.order_by("id").filter(category_owner=current_user)


        context = { 
            "event": current_event, 
            "error_message": error_message,
            "categories": categories,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_event",
                                                  log_data=f"Открыта страница изменения события №{event_id}",
                                                  user=current_user)
        return render(request, "CalendarApp/change_event.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_event",
                                                  log_data=f"Ошибка отркытия страницы изменения события №{event_id}: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def change_event_send(request, event_id):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Event.objects.filter(id=event_id).exists(): raise Exception("Событие не существует")
        current_event = Apps.CalendarApp.models.Event.objects.get(id=event_id)
        if current_event.category.category_owner != current_user: return render(request, "Common/403.html")

        if not Apps.CalendarApp.models.Category.objects.filter(id=int(request.POST["category"])).exists(): raise Exception("Календарь не найден")
        current_event.category = Apps.CalendarApp.models.Category.objects.get(id=int(request.POST["category"]))
        if current_event.category.category_owner != current_user: raise Exception(f"Нет доступа к календарю {current_event.category}")
        current_event.name_event = str(request.POST["name_event"])
        if current_event.name_event.__len__() < 1: raise Exception("Наименование события не может быть пустым")
        current_event.description_event = request.POST["description_event"]
        current_event.date_time_begin = current_event.get_datetime(str(request.POST["date_time_begin"]))
        current_event.date_time_end = current_event.get_datetime(str(request.POST["date_time_end"]))
        current_event.place = str(request.POST["place"])
        current_event.is_public = not request.POST.get("is_public", None) is None
        attach_file_mode = str(request.POST["attach_file_mode"])
        if attach_file_mode == "clear": current_event.attach_file = None
        if attach_file_mode == "new": current_event.attach_file = request.FILES.get("attach_file", None)
        current_event.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_event_send",
                                                  log_data=f"Изменено событие №{event_id}",
                                                  user=current_user)
        return show_event(request, event_id, success_message="Изменения успешно сохранены")

    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_event_send",
                                                  log_data=f"Ошибка изменения события события №{event_id}: {str(ex)}",
                                                  user=current_user)
        return change_event(request, event_id, f"Ошибка: {str(ex)}")



@django.contrib.auth.decorators.login_required
def change_category(request, category_id, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Category.objects.filter(id=category_id).exists(): raise Exception("Календарь не существует")
        current_category = Apps.CalendarApp.models.Category.objects.get(id=category_id)
        if current_category.category_owner != current_user: return render(request, "Common/403.html")

        context = {
            "form": Apps.CalendarApp.forms.ChangeCategoryForm({ "category_name": current_category.category_name }),
            "category": current_category, 
            "error_message": error_message,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_category",
                                                  log_data=f"Открыта страница изменения календаря №{category_id}",
                                                  user=current_user)

        return render(request, 'CalendarApp/change_category.html', context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_category",
                                                  log_data=f"Ошибка открытия страницы изменения календаря №{category_id}: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def change_category_send(request, category_id):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Category.objects.filter(id=category_id).exists(): raise Exception("Календарь не существует")
        current_category = Apps.CalendarApp.models.Category.objects.get(id=category_id)
        if current_category.category_owner != current_user: return render(request, "Common/403.html")

        form = Apps.CalendarApp.forms.ChangeCategoryForm(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")

        current_category.category_name = form.cleaned_data["category_name"]
        if current_category.category_name.__len__() < 1: raise Exception("Имя календаря не может быть пустым")
        if Apps.CalendarApp.models.Category.objects.filter(category_name=current_category.category_name).exists(): raise Exception("Календарь с таким именем уже существует")
        current_category.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_category_send",
                                                  log_data=f"Изменен календарь №{category_id}",
                                                  user=current_user)

        return django.http.HttpResponseRedirect(django.urls.reverse('CalendarApp:list_events'))
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.change_category_send",
                                                  log_data=f"Ошибка изменения календаря №{category_id}: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def add_category(request, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        context = { 
            "form": Apps.CalendarApp.forms.AddCategoryForm(), 
            "error_message": error_message,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_category",
                                                  log_data=f"Открыта страница создания календаря",
                                                  user=current_user)
        return render(request, "CalendarApp/add_category.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_category",
                                                  log_data=f"Ошибка открытия страницы создания календаря: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def add_category_send(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        
        form = Apps.CalendarApp.forms.AddCategoryForm(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")

        new_category = Apps.CalendarApp.models.Category()
        new_category.category_name = form.cleaned_data["category_name"]
        if new_category.category_name.__len__() < 1: raise Exception("Имя календаря не может быть пустым")
        if Apps.CalendarApp.models.Category.objects.filter(category_name=new_category.category_name).exists(): raise Exception("Календарь с таким именем уже существует")
        new_category.category_owner = current_user
        new_category.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_category_send",
                                                  log_data=f"Добавлен новый календарь",
                                                  user=current_user)
        
        return django.http.HttpResponseRedirect(django.urls.reverse("CalendarApp:list_events"))

    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_category_send",
                                                  log_data=f"Ошибка создания календаря: {str(ex)}",
                                                  user=current_user)
        return add_category(request, f"Ошибка: {str(ex)}")



@django.contrib.auth.decorators.login_required
def add_remind(request, event_id, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Event.objects.filter(id=event_id).exists(): raise Exception("Событие не существует")
        current_event = Apps.CalendarApp.models.Event.objects.get(id=event_id)
        if current_event.category.category_owner != current_user: return render(request, "Common/403.html")

        context = { 
            "form": Apps.CalendarApp.forms.AddRemindForm(),
            "event": current_event,
            "error_message": error_message,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_remind",
                                                  log_data=f"Открыта страница создания напоминания для события №{event_id}",
                                                  user=current_user)
        return render(request, "CalendarApp/add_remind.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_remind",
                                                  log_data=f"Ошибка открытия страницы создания напоминания для события №{event_id}: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def add_remind_send(request, event_id):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Event.objects.filter(id=event_id).exists(): raise Exception("Событие не существует")
        current_event = Apps.CalendarApp.models.Event.objects.get(id=event_id)
        if current_event.category.category_owner != current_user and not current_event.is_public: return render(request, "Common/403.html")
        
        form = Apps.CalendarApp.forms.AddRemindForm(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")

        new_remind = Apps.CalendarApp.models.Remind()
        new_remind.event = current_event
        new_remind.date_time_remind = form.cleaned_data["date_time_remind"]
        new_remind.user_remind = current_user
        new_remind.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_remind_send",
                                                  log_data=f"Добавлено напоминание для события №{event_id}",
                                                  user=current_user)
        
        return django.http.HttpResponseRedirect(django.urls.reverse("CalendarApp:show_event", kwargs={ "event_id": event_id }))

    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.add_remind_send",
                                                  log_data=f"Ошибка создания напоминания для события №{event_id}: {str(ex)}",
                                                  user=current_user)
        return add_remind(request, event_id, f"Ошибка: {str(ex)}")



@django.contrib.auth.decorators.login_required
def delete_remind(request, remind_id):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        if not Apps.CalendarApp.models.Remind.objects.filter(id=remind_id).exists(): raise Exception("Напоминание не существует")
        current_remind = Apps.CalendarApp.models.Remind.objects.get(id=remind_id)
        event_id = current_remind.event.id
        if current_remind.event.category.category_owner != current_user and not current_remind.event.is_public and not current_user.django_user.is_superuser: return render(request, "Common/403.html")

        current_remind.delete()
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.delete_remind",
                                                  log_data=f"Удалено событие №{remind_id}",
                                                  user=current_user)
        return django.http.HttpResponseRedirect(django.urls.reverse('CalendarApp:show_event', kwargs={ "event_id": event_id }))
        
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="CalendarApp", 
                                                  method="views.delete_remind",
                                                  log_data=f"Ошибка удаления события №{remind_id}: {str(ex)}",
                                                  user=current_user)
        return show_event(request, current_remind.event.id, f"Ошибка: {str(ex)}")

