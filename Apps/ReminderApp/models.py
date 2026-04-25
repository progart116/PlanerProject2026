from django.db import models
import Apps.UserLogApp.models

class Reminder(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField('Наименование', max_length=150)
    date_time = models.DateTimeField('Дата и время')
    user = models.ForeignKey(to=Apps.UserLogApp.models.User, verbose_name='Пользователь', on_delete=models.PROTECT)

    class Meta:
        verbose_name = "Напоминание"
        verbose_name_plural = "Напоминания"
        ordering = ["id"]

    def __str__(self):
        return f"{self.id}) {self.name} на {self.date_time.strftime("%d.%m.%Y %H:%M:%S")} (пользователь: {self.user.django_user.username})"
