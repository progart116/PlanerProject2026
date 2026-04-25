from django.urls import path
import Apps.FinanceApp.views

app_name= "FinanceApp"

urlpatterns = [
    path('', Apps.FinanceApp.views.finance_book, name="finance_book"),

    path('deposit/add/', Apps.FinanceApp.views.add_deposit, name="add_deposit"),
    path('deposit/add/send/', Apps.FinanceApp.views.add_deposit_send, name="add_deposit_send"),
    
    path('credit/add/', Apps.FinanceApp.views.add_credit, name="add_credit"),
    path('credit/add/send/', Apps.FinanceApp.views.add_credit_send, name="add_credit_send"),
]