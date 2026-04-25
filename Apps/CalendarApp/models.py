from django.db import models
import Apps.UserLogApp.models
import PlanerProject2026.settings
import datetime



class Category(models.Model):
    id = models.AutoField(primary_key=True)
    category_name = models.CharField('Наименование календаря', max_length=150, unique=True)
    category_owner = models.ForeignKey(to=Apps.UserLogApp.models.User, verbose_name='Владелец календаря', on_delete=models.PROTECT)

    class Meta:
        verbose_name = 'Календарь'
        verbose_name_plural = 'Календари'
        ordering = ["id"]

    def __str__(self):
        return f'{self.id}) {self.category_name} (владелец: {self.category_owner.django_user.username})'



class Event(models.Model):
    id = models.AutoField(primary_key=True)
    name_event = models.CharField('Наименование события', max_length=150)
    description_event = models.TextField('Описание события', null=True, blank=True)
    attach_file = models.FileField(upload_to='CalendarApp/attach_event', verbose_name='Вложение', null=True, blank=True)
    date_time_begin = models.DateTimeField('Дата и время начала', null=True, blank=True)
    date_time_end = models.DateTimeField('Дата и время завершения', null=True, blank=True)
    place = models.CharField('Место', max_length=150, null=True, blank=True)
    category = models.ForeignKey(to=Category, verbose_name='Название календаря', on_delete=models.PROTECT)
    is_public = models.BooleanField('Публичное событие')
    date_time_created = models.DateTimeField("Дата и время создания события", auto_now_add=True)
    date_time_changed = models.DateTimeField("Дата и время последнего изменения события", auto_now=True)

    class Meta:
        verbose_name = 'Событие'
        verbose_name_plural = 'События'
        ordering = ["id"]

    def __str__(self):
        return f'{self.id}) {self.name_event}'
    
    def place_for_html(self):
        if self.place is None: return ""
        else: return self.place

    def is_public_for_html(self):
        if self.is_public: return "Публичное событие"
        else: return "Частное событие"

    def attach_file_link_for_html(self):
        if self.attach_file is None or self.attach_file == "": return ""
        else: return f"{PlanerProject2026.settings.MEDIA_URL}{self.attach_file}"

    def date_time_begin_format_datetime_local(self):
        try:
            month_2_digits = f"0{str(self.date_time_begin.month)}" if str(self.date_time_begin.month).__len__() == 1 else str(self.date_time_begin.month)
            day_2_digits = f"0{str(self.date_time_begin.day)}" if str(self.date_time_begin.day).__len__() == 1 else str(self.date_time_begin.day)
            hour_2_digits = f"0{str(self.date_time_begin.hour)}" if str(self.date_time_begin.hour).__len__() == 1 else str(self.date_time_begin.hour)
            minute_2_digits = f"0{str(self.date_time_begin.minute)}" if str(self.date_time_begin.minute).__len__() == 1 else str(self.date_time_begin.minute)
            return f"{self.date_time_begin.year}-{month_2_digits}-{day_2_digits}T{hour_2_digits}:{minute_2_digits}"
        except: return None
    
    def date_time_end_format_datetime_local(self):
        try:
            month_2_digits = f"0{str(self.date_time_end.month)}" if str(self.date_time_end.month).__len__() == 1 else str(self.date_time_end.month)
            day_2_digits = f"0{str(self.date_time_end.day)}" if str(self.date_time_end.day).__len__() == 1 else str(self.date_time_end.day)
            hour_2_digits = f"0{str(self.date_time_end.hour)}" if str(self.date_time_end.hour).__len__() == 1 else str(self.date_time_end.hour)
            minute_2_digits = f"0{str(self.date_time_end.minute)}" if str(self.date_time_end.minute).__len__() == 1 else str(self.date_time_end.minute)
            return f"{self.date_time_end.year}-{month_2_digits}-{day_2_digits}T{hour_2_digits}:{minute_2_digits}"
        except: return None
    
    def get_datetime(self, html_datetime_local: str):
        if html_datetime_local.__len__() != 16: return None
        year = int(html_datetime_local[0:4])
        month = int(html_datetime_local[5:7])
        day = int(html_datetime_local[8:10])
        hour = int(html_datetime_local[11:13])
        minute = int(html_datetime_local[14:16])
        return datetime.datetime(year, month, day, hour, minute)



class Remind(models.Model):
    id = models.AutoField(primary_key=True)
    event = models.ForeignKey(to=Event, verbose_name='Событие', on_delete=models.PROTECT)
    date_time_remind = models.DateTimeField('Дата и время напоминания')
    user_remind = models.ForeignKey(to=Apps.UserLogApp.models.User, verbose_name='Оповещаемый пользователь', on_delete=models.PROTECT)

    class Meta:
        verbose_name = 'Напоминание о событии'
        verbose_name_plural = 'Напоминания о событиях'
        ordering = ["id"]

    def __str__(self):
        return f'{self.id}) {self.event.name_event}: напомнить пользователю {self.user_remind.django_user.username} в {self.date_time_remind.strftime("%d.%m.%Y %H:%M:%S")}'



