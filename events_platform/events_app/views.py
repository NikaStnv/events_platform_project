from django.shortcuts import render
from rest_framework import viewsets, permissions
from events_app.models import Event, Speaker, Registration, Organizer
from api_app.serializers import EventSerializer, SpeakerSerializer, RegistrationSerializer, OrganizerSerializer
from config.constants import EventStatus, EventType
from django.db.models import Q


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly] # базові права
    
    def get_queryset(self):
        queryset = super().get_queryset() # базовий queryset
        user = self.request.user  # поточний користувач
        
        if not user.is_authenticated:  # Аноніми - тільки активні опубліковані події
            return queryset.filter(
                is_active=True,
                event_status__in=['PUBLISHED']
            )
        
        if user.user_type == 'CLIENT':
            return queryset.filter(
                is_active=True,
                event_status__in=['PUBLISHED']
            )
        
        if user.user_type == 'SPEAKER':
            return queryset.filter(
                Q(speakers__user=user) |  # свої події
                Q(is_active=True, event_status__in=['PUBLISHED', 'ARCHIVED'])  # або опубліковані та архівовані
            )
        
        if user.user_type == 'ORGANIZER':
            return queryset.filter(
                Q(organizer=user) |  
                Q(is_active=True, event_status__in=['PUBLISHED', 'ARCHIVED'])  
            )
        
        if user.user_type == 'MODERATOR':
            return queryset.filter(is_active=True)
        
        if user.user_type in ['ADMIN', 'SUPERUSER']:
            return queryset.all()
        
        return queryset.none()


class SpeakerViewSet(viewsets.ModelViewSet):
    queryset = Speaker.objects.all()
    serializer_class = SpeakerSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        
        # Анонимы и клиенты → только активные спикеры
        if not user.is_authenticated or user.user_type == 'CLIENT':
            return Speaker.objects.filter(is_active=True)
        
        # СПИКЕРЫ → только свой профиль
        if user.user_type == 'SPEAKER':
            return Speaker.objects.filter(user=user, is_active=True)
        
        # ОРГАНИЗАТОРЫ, МОДЕРАТОРЫ → все активные спикеры
        if user.user_type in ['ORGANIZER', 'MODERATOR']:
            return Speaker.objects.filter(is_active=True)
        
        # АДМИНЫ и СУПЕРЮЗЕРЫ → ВСЕ спикеры
        if user.user_type in ['ADMIN', 'SUPERUSER']:
            return Speaker.objects.all()
        
        return Speaker.objects.none()

class RegistrationViewSet(viewsets.ModelViewSet):
    queryset = Registration.objects.all()
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        
        # КЛИЕНТЫ → только свои регистрации
        if user.user_type == 'CLIENT':
            return Registration.objects.filter(user=user, is_active=True)
        
        # СПИКЕРЫ → только свои регистрации (как участники)
        if user.user_type == 'SPEAKER':
            return Registration.objects.filter(user=user, is_active=True)
        
        # ОРГАНИЗАТОРЫ → регистрации на свои события
        if user.user_type == 'ORGANIZER':
            return Registration.objects.filter(event__organizer=user, is_active=True)
        
        # МОДЕРАТОРЫ → все активные регистрации
        if user.user_type == 'MODERATOR':
            return Registration.objects.filter(is_active=True)
        
        # АДМИНЫ и СУПЕРЮЗЕРЫ → ВСЕ регистрации
        if user.user_type in ['ADMIN', 'SUPERUSER']:
            return Registration.objects.all()
        
        return Registration.objects.none()
    
    
class OrganizerViewSet(viewsets.ModelViewSet):
    queryset = Organizer.objects.all()
    serializer_class = OrganizerSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        
        # Анонимы и клиенты → только активные организаторы
        if not user.is_authenticated or user.user_type == 'CLIENT':
            return Organizer.objects.filter(is_active=True)
        
        # ОРГАНИЗАТОРЫ → только свой профиль
        if user.user_type == 'ORGANIZER':
            return Organizer.objects.filter(user=user, is_active=True)
        
        # МОДЕРАТОРЫ → все активные организаторы
        if user.user_type == 'MODERATOR':
            return Organizer.objects.filter(is_active=True)
        
        # АДМИНЫ и СУПЕРЮЗЕРЫ → ВСЕ организаторы
        if user.user_type in ['ADMIN', 'SUPERUSER']:
            return Organizer.objects.all()
        
        return Organizer.objects.none()
