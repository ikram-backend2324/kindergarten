from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),

    # Frontend template routes
    path('', TemplateView.as_view(template_name='index.html'), name='dashboard'),
    path('children/', TemplateView.as_view(template_name='children.html'), name='children'),
    path('groups/', TemplateView.as_view(template_name='groups.html'), name='groups'),
    path('attendance/', TemplateView.as_view(template_name='attendance.html'), name='attendance'),
    path('announcements/', TemplateView.as_view(template_name='announcements.html'), name='announcements'),
    path('menu/', TemplateView.as_view(template_name='menu.html'), name='menu'),
    path('staff/', TemplateView.as_view(template_name='staff.html'), name='staff'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
