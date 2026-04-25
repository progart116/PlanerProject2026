from django.db import models
import Apps.UserLogApp.models



class Note(models.Model):
    id = models.AutoField(primary_key=True)
    header = models.CharField(max_length=500, verbose_name="Заголовок заметки")
    content = models.TextField(verbose_name="Содержание заметки")
    date_time_created = models.DateTimeField(auto_now_add=True)
    date_time_modified = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(to=Apps.UserLogApp.models.User, verbose_name="Пользователь", on_delete=models.PROTECT)
    deleted = models.BooleanField(verbose_name="Удалено", default=False)

    class Meta:
        verbose_name = "Заметка"
        verbose_name_plural = "Заметки"
        ordering = ["id"]

    def __str__(self):
        return f"{self.id}) {self.header} (последнее изменение {self.date_time_modified.strftime("%d.%m.%Y")})"