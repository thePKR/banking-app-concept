from django.shortcuts import render, redirect
from accounts.models import BankAccount
from .models import Transaction
from .forms import TransactionForm

def deposit(request):
    form = TransactionForm(request.POST or None)
    if form.is_valid():
        acc = BankAccount.objects.get(account_number=form.cleaned_data['account_number'])
        amt = form.cleaned_data['amount']
        acc.balance += amt
        acc.save()
        Transaction.objects.create(account=acc, transaction_type='DEPOSIT', amount=amt)
        return redirect('/')
    return render(request, 'transactions/form.html', {'form': form})

def withdraw(request):
    form = TransactionForm(request.POST or None)
    if form.is_valid():
        acc = BankAccount.objects.get(account_number=form.cleaned_data['account_number'])
        amt = form.cleaned_data['amount']
        if acc.balance >= amt:
            acc.balance -= amt
            acc.save()
            Transaction.objects.create(account=acc, transaction_type='WITHDRAW', amount=amt)
        return redirect('/')
    return render(request, 'transactions/form.html', {'form': form})

def transfer(request):
    if request.method == 'POST':
        from_acc = BankAccount.objects.get(account_number=request.POST['from_acc'])
        to_acc = BankAccount.objects.get(account_number=request.POST['to_acc'])
        amt = float(request.POST['amount'])

        if from_acc.balance >= amt:
            from_acc.balance -= amt
            to_acc.balance += amt
            from_acc.save()
            to_acc.save()

            Transaction.objects.create(account=from_acc, transaction_type='TRANSFER', amount=amt)
            Transaction.objects.create(account=to_acc, transaction_type='TRANSFER', amount=amt)

        return redirect('/')
    return render(request, 'transactions/transfer.html')
