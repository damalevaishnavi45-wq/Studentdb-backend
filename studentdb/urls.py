
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve
from studentapp.views import media_diagnostic

urlpatterns = [
    path('admin/media-diagnostic/', media_diagnostic, name='media_diagnostic'),
    path('admin/', admin.site.urls),
    path('', include('studentapp.urls')),
]

# Serve uploaded files on Render
urlpatterns += [
    re_path(
        r'^media/(?P<path>.*)$',
        serve,
        {'document_root': settings.MEDIA_ROOT}
    ),
]
