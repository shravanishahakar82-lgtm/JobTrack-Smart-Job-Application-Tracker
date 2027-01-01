from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # JobTrack application
    path('', include('jobs.urls')),

    # Login, logout and password management
    path('accounts/', include('django.contrib.auth.urls')),
]