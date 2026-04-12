from django.urls import path
from . import views

urlpatterns = [
    path('', views.client_table, name='client_table'),
    path('client_create/', views.clientModal, name='client_create'),
    path('client_edit/<int:id>/', views.clientModal, name='client_edit'),
    path('client_delete/<int:id>/', views.client_delete, name='client_delete'),
]