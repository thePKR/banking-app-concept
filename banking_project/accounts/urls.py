from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create-customer/', views.create_customer),
    path('create-account/', views.create_account),
]
