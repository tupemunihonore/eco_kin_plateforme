from django.contrib import admin
from django.urls import path, include
from django.conf import settings             # Ajoute cet import
from django.conf.urls.static import static   # Ajoute cet import

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
]

# Permet de servir les fichiers médias en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)