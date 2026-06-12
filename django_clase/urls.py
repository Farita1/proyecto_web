from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sap.urls')), # Incluye las rutas organizadas de la aplicación
]