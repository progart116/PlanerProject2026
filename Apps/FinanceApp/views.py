from django.shortcuts import render
import Apps.FinanceApp.models
import Apps.UserLogApp.models
import django.contrib.auth.decorators
import django.views.decorators.http
import Apps.FinanceApp.forms
import datetime
import django.http
import django.urls



@django.contrib.auth.decorators.login_required
def finance_book(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        book = Apps.FinanceApp.models.Book.objects.order_by("date").order_by("time").filter(user=current_user)

        context = {
            "book": book,
        }
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.finance_book",
                                                  log_data="Открыта финансовая книжка",
                                                  user=current_user)
        return render(request, "FinanceApp/book.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.finance_book",
                                                  log_data=f"Ошибка открытия финансовой книжки: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
def add_deposit(request, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        context = { 
            "form": Apps.FinanceApp.forms.AddDepositForm(), 
            "error_message": error_message,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_deposit",
                                                  log_data=f"Открыта страница добавления дохода",
                                                  user=current_user)
        return render(request, "FinanceApp/add_deposit.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_deposit",
                                                  log_data=f"Ошибка открытия страницы добавления дохода: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def add_deposit_send(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        
        form = Apps.FinanceApp.forms.AddDepositForm(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")

        new_operation = Apps.FinanceApp.models.Book()
        new_operation.user = current_user
        new_operation.date = form.cleaned_data["date"]
        new_operation.time = form.cleaned_data["time"]
        new_operation.is_deposit = True
        new_operation.amount = form.cleaned_data["amount"]
        new_operation.balance = new_operation.amount
        new_operation.reason = form.cleaned_data["reason"]
        
        if Apps.FinanceApp.models.Book.objects.filter(user=current_user).exists():
            last_operation = Apps.FinanceApp.models.Book.objects.order_by("date").order_by("time").filter(user=current_user).last()
            new_operation.balance = last_operation.balance + new_operation.amount
            new_datetime = datetime.datetime(new_operation.date.year, new_operation.date.month, new_operation.date.day, new_operation.time.hour, new_operation.time.minute, new_operation.time.second)
            last_datetime = datetime.datetime(last_operation.date.year, last_operation.date.month, last_operation.date.day, last_operation.time.hour, last_operation.time.minute, last_operation.time.second)
            if (new_datetime <= last_datetime): raise Exception(f"Текущая операция не должна быть раньше последней операции: {last_datetime.strftime("%d.%m.%Y %H:%M:%S")}")
        
        new_operation.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_deposit_send",
                                                  log_data=f"Добавлен новый доход",
                                                  user=current_user)
        
        return django.http.HttpResponseRedirect(django.urls.reverse("FinanceApp:finance_book"))

    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_deposit_send",
                                                  log_data=f"Ошибка добавления дохода: {str(ex)}",
                                                  user=current_user)
        return add_deposit(request, f"Ошибка: {str(ex)}")




@django.contrib.auth.decorators.login_required
def add_credit(request, error_message=""):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        context = { 
            "form": Apps.FinanceApp.forms.AddDepositForm(), 
            "error_message": error_message,
        }

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_credit",
                                                  log_data=f"Открыта страница добавления расхода",
                                                  user=current_user)
        return render(request, "FinanceApp/add_credit.html", context)
    
    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_credit",
                                                  log_data=f"Ошибка открытия страницы добавления расхода: {str(ex)}",
                                                  user=current_user)
        return render(request, "Common/500.html", { "error": str(ex) }, status=500)



@django.contrib.auth.decorators.login_required
@django.views.decorators.http.require_http_methods(["POST"])
def add_credit_send(request):
    try:
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(request.user))
        
        form = Apps.FinanceApp.forms.AddDepositForm(request.POST)
        if not form.is_valid(): raise Exception(f"Заполнены некорректные данные в форме добавления: {str(form.errors)}")

        new_operation = Apps.FinanceApp.models.Book()
        new_operation.user = current_user
        new_operation.date = form.cleaned_data["date"]
        new_operation.time = form.cleaned_data["time"]
        new_operation.is_deposit = False
        new_operation.amount = form.cleaned_data["amount"]
        new_operation.balance = new_operation.amount
        new_operation.reason = form.cleaned_data["reason"]
        
        if Apps.FinanceApp.models.Book.objects.filter(user=current_user).exists():
            last_operation = Apps.FinanceApp.models.Book.objects.order_by("date").order_by("time").filter(user=current_user).last()
            new_operation.balance = last_operation.balance - new_operation.amount
            new_datetime = datetime.datetime(new_operation.date.year, new_operation.date.month, new_operation.date.day, new_operation.time.hour, new_operation.time.minute, new_operation.time.second)
            last_datetime = datetime.datetime(last_operation.date.year, last_operation.date.month, last_operation.date.day, last_operation.time.hour, last_operation.time.minute, last_operation.time.second)
            if (new_datetime <= last_datetime): raise Exception(f"Текущая операция не должна быть раньше последней операции: {last_datetime.strftime("%d.%m.%Y %H:%M:%S")}")
        
        new_operation.save()

        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_credit_send",
                                                  log_data=f"Добавлен новый расход",
                                                  user=current_user)
        
        return django.http.HttpResponseRedirect(django.urls.reverse("FinanceApp:finance_book"))

    except Exception as ex:
        Apps.UserLogApp.models.Log.objects.create(source_ip=request.META.get('HTTP_X_FORWARDED_FOR', 'unknown'), 
                                                  application="FinanceApp", 
                                                  method="views.add_credit_send",
                                                  log_data=f"Ошибка добавления расхода: {str(ex)}",
                                                  user=current_user)
        return add_credit(request, f"Ошибка: {str(ex)}")
    



