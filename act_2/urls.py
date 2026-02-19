from django.contrib import admin
from django.urls import path
from base import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add/', views.home_view, name='home'),         
    path('show/', views.show_records, name='show'), 
]