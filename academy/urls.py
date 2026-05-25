from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('courses/', views.courses, name='courses'),
    path('admissions/', views.admissions, name='admissions'),
    path('admissions/success/', views.admissions_success, name='admissions_success'),
    path('contact/', views.contact, name='contact'),
]
