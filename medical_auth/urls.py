from django.urls import path
from medical_auth.views import dashboard_view

urlpatterns = [
    path('dashboard/', dashboard_view, name='dashboard'),
]