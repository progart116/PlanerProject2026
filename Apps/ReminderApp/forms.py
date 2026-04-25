import django.forms

class AddReminderForm(django.forms.Form):
    date_time = django.forms.DateTimeField(label="Дата и время", required=True, widget=django.forms.DateTimeInput(attrs={ "type": "datetime-local" }))
    name = django.forms.CharField(label="Наименование", max_length=150, required=True, widget=django.forms.TextInput())
    