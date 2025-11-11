from django.urls import path
from network import views

urlpatterns = [
    path('', views.submit_request, name='submit_request'),
    path('leases/', views.view_leases, name='view_leases'),
]