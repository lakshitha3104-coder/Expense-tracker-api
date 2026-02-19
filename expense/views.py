from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .forms import ExpenseForm
from .models import Expense
from .serializer import ExpenseSerializer


# Create your views here.
@login_required
def add_expense(request):


    if request.method == "POST":
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('add_expense')
    else:
        form = ExpenseForm()
    expenses = Expense.objects.filter(user=request.user)
    return render(request,'expense/add_expense.html',{'form':form,'expenses':expenses})
def user_logout(request):
    logout(request)
    return redirect('login')
@login_required
def delete_expence(request, id):
    expense = get_object_or_404(Expense,id =id)
    if expense.user == request.user:
        expense.delete()
    return redirect("add_expense")

class ExpenseViewSet(ModelViewSet):

    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return  Expense.objects.filter(user = self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


