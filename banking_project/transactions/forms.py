from django import forms

class TransactionForm(forms.Form):
    account_number = forms.CharField()
    amount = forms.FloatField()
