# hospital_stock/urls.py

from django.contrib import admin
from django.urls import path, include

# Importações necessárias para configurar arquivos estáticos/mídia
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('django.contrib.auth.urls')), 
    path('', include('catalog.urls')), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)