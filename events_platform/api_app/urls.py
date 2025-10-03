from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from events_app.views import EventViewSet, SpeakerViewSet, RegistrationViewSet, OrganizerViewSet
from users_app.views import UserViewSet, register_user, login_user, logout_user, get_current_user

router = DefaultRouter()
router.register(r'events', EventViewSet)
router.register(r'speakers', SpeakerViewSet)
router.register(r'registrations', RegistrationViewSet)
router.register(r'organizers', OrganizerViewSet)
router.register(r'users', UserViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/register/', register_user, name='register'),
    path('auth/login/', login_user, name='login'),
    path('auth/logout/', logout_user, name='logout'),
    path('auth/me/', get_current_user, name='current_user'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]