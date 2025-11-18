
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('', include('online_enrolments.urls')),
    path('admin/', admin.site.urls),
    path('account/',include('accounts.urls')),
]
