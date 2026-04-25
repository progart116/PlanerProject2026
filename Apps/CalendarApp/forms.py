import django.forms
import Apps.CalendarApp.models
import Apps.UserLogApp.models



class AddEventForm(django.forms.Form):
    category = django.forms.ChoiceField(label="Календарь", required=True, choices=(("1","2"),("3","4"),("5","6")))
    name_event = django.forms.CharField(label="Наименование события", max_length=150, required=True, widget=django.forms.TextInput())
    description_event = django.forms.CharField(label="Описание события", required=False, widget=django.forms.Textarea(attrs={'rows': 3}))    
    date_time_begin = django.forms.DateTimeField(label="Дата и время начала", required=False, widget=django.forms.DateTimeInput(attrs={ "type": "datetime-local" }))
    date_time_end = django.forms.DateTimeField(label="Дата и время завершения", required=False, widget=django.forms.DateTimeInput(attrs={ "type": "datetime-local" }))
    place = django.forms.CharField(label="Место", max_length=150, required=False, widget=django.forms.TextInput())
    is_public = django.forms.BooleanField(label="Публичное событие", required=False)
    attach_file = django.forms.FileField(label="Вложение", required=False)

    def get_categories(self, login):
        current_user = Apps.UserLogApp.models.User.objects.get(django_user__username=str(login))
        categories = Apps.CalendarApp.models.Category.objects.order_by("id").filter(category_owner=current_user)
        choises = list()
        for category in categories: choises.append((category.id, category.category_name))
        choises = tuple(choises)
        return choises

    def __init__(self, *args, **kwargs):
        login = kwargs.pop('login', None)
        super().__init__(*args, **kwargs)
        self.fields['category'].choices = self.get_categories(login)



class AddCategoryForm(django.forms.Form):
    category_name = django.forms.CharField(label="Наименование календаря", max_length=150, required=True, widget=django.forms.TextInput())



class ChangeCategoryForm(django.forms.Form):
    category_name = django.forms.CharField(label="Наименование календаря", max_length=150, required=True, widget=django.forms.TextInput())



class AddRemindForm(django.forms.Form):
    date_time_remind = django.forms.DateTimeField(label="Дата и время напоминания", required=True, widget=django.forms.DateTimeInput(attrs={ "type": "datetime-local" }))






