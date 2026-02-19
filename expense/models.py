from django.contrib.auth.models import User
from django.db import models
from django.db.models import CASCADE


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Expense(models.Model):
    title = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    date = models.DateField()
    description = models.TextField(blank = True)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Budget(models.Model):
    month = models.CharField(max_length=40)
    limit_amount = models.DecimalField(max_digits=20,decimal_places=2)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.month