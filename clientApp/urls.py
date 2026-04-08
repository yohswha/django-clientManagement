from django.urls import path
from . import views

urlpatterns = [
    path('', views.client_table, name='client_table'),
    path('client_create/', views.clientModal, name='client_create'),
    path('client_edit/<int:id>/', views.clientModal, name='client_edit'),
    path('client_delete/<int:id>/', views.client_delete, name='client_delete'),

    # path('client_form/', views.client_form, name='client_form'),
    # path('client_edit/<int:id>/', views.client_edit, name='client_edit'),
    # path('client_delete/<int:id>/', views.client_delete, name='client_delete'),
    # path('client_save/', views.client_save, name='client_save'),
]