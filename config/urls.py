"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path
# Импортируем твою вьюху из приложения medical_auth
from medical_auth.views import dashboard_view

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Подключаем дашборд на главный адрес (чтобы открывался сразу при переходе на http://127.0.0.1:8000/)
    path('', dashboard_view, name='dashboard'),
]