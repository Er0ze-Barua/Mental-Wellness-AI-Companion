# project/urls.py

from django.contrib import admin
# Make sure 'include' is added to this line
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line tells Django to look in our companion/urls.py file for other routes
    path('', include('companion.urls')), 
]