from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),            # Home page
    path('posts/', views.posts, name='posts'),    # Posts page
    path('about/', views.about, name='about'),    # About page
    path('login/', auth_views.LoginView.as_view(template_name='blog/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('create/', views.create_post, name='create_post'),

]
