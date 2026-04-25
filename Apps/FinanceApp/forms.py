import django.forms



class AddDepositForm(django.forms.Form):
    date = django.forms.DateField(label="Дата", required=True, widget=django.forms.DateInput(attrs={ "type": "date" }))
    time = django.forms.TimeField(label="Время", required=True, widget=django.forms.TimeInput(attrs={ "type": "time" }))
    amount = django.forms.DecimalField(label="Сумма", required=True, widget=django.forms.NumberInput(attrs={ "type": "number", "min": "0", "step": "0.01" }))
    reason = django.forms.CharField(label="Основание", max_length=150, required=True, widget=django.forms.TextInput())
    