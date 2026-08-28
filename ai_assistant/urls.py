from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('scholarships/', include('scholarships.urls')),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('universities/', include('universities.urls')),
    path('community/', include('community.urls')),
    path('academy/', include('academy.urls')),
    path('ai/', include('ai_assistant.urls')), # নতুন লাইন
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)