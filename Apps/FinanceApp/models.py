from django.db import models
import Apps.UserLogApp.models



class Book(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(to=Apps.UserLogApp.models.User, verbose_name="Владелец книжки", on_delete=models.PROTECT)
    date = models.DateField("Дата операции")
    time = models.TimeField("Время операции")
    is_deposit = models.BooleanField("Приход/расход")
    amount = models.DecimalField("Сумма операции", max_digits=12, decimal_places=2)
    balance = models.DecimalField("Баланс", max_digits=12, decimal_places=2)
    reason = models.CharField("Основание", max_length=150)

    class Meta:
        verbose_name = "Финансовая книжка"
        verbose_name_plural = "Финансовые книжки"
        ordering = ["id"]

    def __str__(self):
        sign_amount = "+" if self.is_deposit else "-"
        return f"{self.id}) {self.date.strftime("%d.%m.%Y")} {self.time.strftime("%H:%M:%S")} {sign_amount}{self.amount} (основание: {self.reason})"
    
    def amount_money_format(self):
        return self.money_format(self.amount)

    def balance_money_format(self):
        return self.money_format(self.balance)
    
    def money_format(self, money):
        number_str = str(money)
        balance_integer = ""
        balance_float = ".00"
        if number_str.__contains__("."): 
            balance_integer = number_str[0:number_str.index(".", 0)]
            balance_float = number_str[number_str.index(".", 0):]
        else: balance_integer = number_str
        balance_integer_separated = ""
        counter = 0
        for position in range(len(balance_integer) - 1, -1, -1):
            balance_integer_separated = balance_integer[position] + balance_integer_separated
            counter += 1
            if counter == 3:
                balance_integer_separated = " " + balance_integer_separated
                counter = 0
        if balance_integer_separated[0] == " ": balance_integer_separated = balance_integer_separated[1:]
        return f"{balance_integer_separated}{balance_float}"
    


class Deposit(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(to=Apps.UserLogApp.models.User, verbose_name="Владелец операции", on_delete=models.PROTECT)
    date = models.DateField("Дата операции")
    time = models.TimeField("Время операции")
    amount = models.DecimalField("Сумма операции", max_digits=12, decimal_places=2)
    reason = models.CharField("Основание операции", max_length=150)

    class Meta:
        verbose_name = "Доход"
        verbose_name_plural = "Доходы"
        ordering = ["id"]

    def __str__(self):
        return f"{self.id}) {self.date.strftime("%d.%m.%Y")} {self.time.strftime("%H:%M:%S")} +{self.amount} (основание: {self.reason})"



class Credit(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(to=Apps.UserLogApp.models.User, verbose_name="Владелец операции", on_delete=models.PROTECT)
    date = models.DateField("Дата операции")
    time = models.TimeField("Время операции")
    amount = models.DecimalField("Сумма операции", max_digits=12, decimal_places=2)
    reason = models.CharField("Основание операции", max_length=150)

    class Meta:
        verbose_name = "Расход"
        verbose_name_plural = "Расходы"
        ordering = ["id"]

    def __str__(self):
        return f"{self.id}) {self.date.strftime("%d.%m.%Y")} {self.time.strftime("%H:%M:%S")} -{self.amount} (основание: {self.reason})"
    



