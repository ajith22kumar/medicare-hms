from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda r: redirect('/dashboard/')),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('analytics.urls', namespace='analytics')),
    path('appointments/', include('appointments.urls', namespace='appointments')),
    path('patients/', include('patients.urls', namespace='patients')),
    path('doctors/', include('doctors.urls', namespace='doctors')),
    path('api/', include('appointments.api_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
