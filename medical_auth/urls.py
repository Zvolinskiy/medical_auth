from django.urls import path, include
from medical_auth.views import dashboard_view, register_view

urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    path('register/', register_view, name='register'),
    path('dashboard/', dashboard_view, name='dashboard'),
]