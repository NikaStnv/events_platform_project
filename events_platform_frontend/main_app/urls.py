from django.urls import path
from main_app import views

urlpatterns = [
    # HTML Pages
    path('', views.home, name='home'),
    path('events/', views.events_list, name='events_list'),
    path('events/<int:event_id>/', views.event_detail, name='event_detail'),
    path('speakers/', views.speakers_list, name='speakers_list'),
    path('speakers/<int:speaker_id>/', views.speaker_detail, name='speaker_detail'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
]