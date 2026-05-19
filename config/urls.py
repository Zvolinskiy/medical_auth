from django.contrib import admin
from django.urls import path, include

from medical_auth.views import dashboard_view, register_view
urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('accounts/', include('django.contrib.auth.urls')),
    
    path('register/', register_view, name='register'),
    
    path('', dashboard_view, name='dashboard'),
]