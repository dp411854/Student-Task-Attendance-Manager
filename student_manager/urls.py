"""student_manager URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Frontend apps
    path('', include('dashboard.urls')),
    path('accounts/', include('accounts.urls')),
    path('tasks/', include('tasks.urls')),
    path('attendance/', include('attendance.urls')),

    # REST API
    path('api/', include('accounts.api_urls')),
    path('api/tasks/', include('tasks.api_urls')),
    path('api/attendance/', include('attendance.api_urls')),
    path('api/dashboard/', include('dashboard.api_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'dashboard.views.custom_404'
