import django.forms

class AddNoteForm(django.forms.Form):
    header = django.forms.CharField(label="Заголовок", max_length=500, required=True, widget=django.forms.TextInput())
    content = django.forms.CharField(label="Содержание", required=True, widget=django.forms.Textarea(attrs={'rows': 5}))


    