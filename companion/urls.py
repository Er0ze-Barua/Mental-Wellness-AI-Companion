# companion/urls.py

from django.urls import path, include
from . import views

urlpatterns = [
    # --- Authentication ---
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('reset-password/', views.reset_password_view, name='reset_password'),

    # --- Core App Flow ---
    path('', views.intro_view, name='intro'),
    path('mood-confirm/', views.mood_confirm_view, name='mood_confirm'),
    path('chat/', views.default_chat_view, name='default_chat'),
    
    # --- Crisis ---
    path('crisis-chat/', views.crisis_chat_view, name='crisis_chat'),
    
    # --- Dashboard ---
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # --- Activities ---
    path('process-summary/', views.process_chat_summary, name='process_chat_summary'),
    path('activities/', views.activity_select_view, name='activity_select'),
    
    # --- THIS IS THE FIX ---
    # We replaced 'activity_placeholder' with 'activity_detail' that accepts a title
    path('activity/<str:title>/', views.activity_detail_view, name='activity_detail'),
]