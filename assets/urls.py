from django.urls import path
from . import views

urlpatterns = [

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Assets
    path('assets/', views.asset_list, name='asset_list'),
    path('assets/add/', views.asset_create, name='asset_create'),
    path('assets/edit/<int:id>/', views.asset_update, name='asset_update'),
    path('assets/delete/<int:id>/', views.asset_delete, name='asset_delete'),

    # Inventory
    path('inventory/', views.inventory_list, name='inventory_list'),
    path('inventory/add/', views.inventory_create, name='inventory_create'),

    # Assignments
    path('assignments/', views.assignment_list, name='assignment_list'),
    path('assignments/add/', views.assignment_create, name='assignment_create'),

    # Repair Tickets
    path('repairs/', views.repair_list, name='repair_list'),
    path('repairs/add/', views.repair_create, name='repair_create'),
]
# APIs
path('api/assets/', views.asset_api),
path('api/inventory/', views.inventory_api),
path('api/assignments/', views.assignment_api),
path('api/repairs/', views.repair_api),