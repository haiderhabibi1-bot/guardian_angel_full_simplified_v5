from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_customer, name='register_customer'),
    path('register-lawyer/', views.register_lawyer, name='register_lawyer'),
    path('logout/', views.simple_logout, name='logout'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
]
