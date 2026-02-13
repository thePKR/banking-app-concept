from django import forms
from .models import Customer, BankAccount

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'

class AccountForm(forms.ModelForm):
    class Meta:
        model = BankAccount
        fields = '__all__'
