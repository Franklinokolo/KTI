from django.urls import path
from .import views

app_name = 'site'

urlpatterns = [
    path('', views.IndexView, name='home'),
    path('about/', views.AboutView,  name='about-page'),
    path('programs/', views.ProgramView,  name='programs'),
    path('contact/', views.ContactView,  name='contact'),

]
