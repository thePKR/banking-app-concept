from django.shortcuts import render, redirect
from .models import Customer, BankAccount
from .forms import CustomerForm, AccountForm

def dashboard(request):
    accounts = BankAccount.objects.all()
    return render(request, 'accounts/dashboard.html', {'accounts': accounts})

def create_customer(request):
    form = CustomerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request, 'accounts/form.html', {'form': form})

def create_account(request):
    form = AccountForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request, 'accounts/form.html', {'form': form})
