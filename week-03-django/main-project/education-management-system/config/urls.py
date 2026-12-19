from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Built-in authentication routes
    path('accounts/', include('django.contrib.auth.urls')),

    # Application routes
    path('', include('academies.urls')),
]