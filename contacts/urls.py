from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contacts/', views.contact_list, name='contact_list'),
    path('contacts/add/', views.add_contact, name='add_contact'),
    path('feedback/', views.feedback, name='feedback'),
    path('feedback-success/', views.feedback_success, name='feedback_success'),
]