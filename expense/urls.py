from django.urls import path
from.import views
from rest_framework.routers import DefaultRouter

from .views import ExpenseViewSet

router = DefaultRouter()
router.register(r'expenses',ExpenseViewSet,basename='expense')

urlpatterns = [
    path("add/",views.add_expense,name = "add_expense"),
    path("logout/",views.user_logout,name ="logout"),
    path('delete/<int:id>',views.delete_expence,name="delete_expence")
]+ router.urls
