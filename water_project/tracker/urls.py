from django.urls import path
from . import views

urlpatterns = [
    path('', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add/', views.add_water, name='add'),
    path('list/', views.list_water, name='list'),
    path('edit/<int:id>/', views.edit_water, name='edit'),
    path('delete/<int:id>/', views.delete_water, name='delete'),
    path('difference/', views.difference, name='difference'),
]