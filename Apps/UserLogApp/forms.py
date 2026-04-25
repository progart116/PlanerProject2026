import django.forms

class RegisterForm(django.forms.Form):
    login = django.forms.CharField(label="Логин", max_length=50, required=True)
    password = django.forms.CharField(label="Пароль", min_length=4, max_length=30, required=True, widget=django.forms.PasswordInput())

    surname = django.forms.CharField(label="Фамилия", max_length=150, required=True)
    firstname = django.forms.CharField(label="Имя", max_length=150, required=True)
    secondname = django.forms.CharField(label="Отчество", max_length=150, required=True)

    phone = django.forms.CharField(label="Телефон", max_length=15, required=True)
    email = django.forms.CharField(label="E-mail", max_length=150, required=True, widget=django.forms.EmailInput())

    