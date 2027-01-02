from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Built-in authentication routes
    path('accounts/', include('django.contrib.auth.urls')),

    # Application routes
    path('', include('academies.urls')),

    path('api/', include('api.urls')),
]

# Serve uploaded media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)