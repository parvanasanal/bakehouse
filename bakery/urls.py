from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # to store the loged users
    path('users/', views.all_users, name='users'),
    path('manager_dashboard/', views.manager_dashboard, name='manager_dashboard'),
    path('bakery_dashboard/', views.bakery_dashboard, name='bakery_dashboard'),
]
