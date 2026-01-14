from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hello.urls')),
    path('web/', include('web.urls')),
    path('account/', include('account.urls')),
]
