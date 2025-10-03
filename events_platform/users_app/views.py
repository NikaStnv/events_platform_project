from django.db.models import Q  
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from .models import CustomUsers
from api_app.serializers import UserSerializer, UserLoginSerializer, UserRegistrationSerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUsers.objects.filter(is_active=True) # базовий queryset
    serializer_class = UserSerializer  # базовий серіалізатор
    permission_classes = [permissions.IsAuthenticated]   # базові права
    
    def get_queryset(self):  # динамічний queryset в залежності від ролі користувача
        user = self.request.user  
        
        if not user.is_authenticated:     # Аноними - нічого не бачать
            return CustomUsers.objects.none()
        
        if user.user_type == 'CLIENT':     # Клієнти - тільки себе
            return CustomUsers.objects.filter(id=user.id)
        
        if user.user_type == 'SPEAKER':     # Спікери - тільки себе
            return CustomUsers.objects.filter(id=user.id)
        
        if user.user_type == 'ORGANIZER': 
            return CustomUsers.objects.filter(
            Q(id=user.id) |  # Себе
            Q(speaker__isnull=False) | # Всі спікери
            Q(registrations__event__organizer__user=user)  # Користувачі, зареєстровані на їхні події
        ).distinct()
                   
        if user.user_type == 'MODERATOR':
            return CustomUsers.objects.filter(is_active=True) # Активних користувачів
        
        if user.user_type in ['ADMIN', 'SUPERUSER']:
            return CustomUsers.objects.all() # Всіх користувачів
        
        return CustomUsers.objects.none()
    
    def get_permissions(self):
        # Динамічні права в залежності від дії
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.IsAuthenticated]
        elif self.action in ['create']:
            permission_classes = [permissions.AllowAny]
        else:  # update, partial_update, destroy
            permission_classes = [permissions.IsAdminUser & permissions.IsAuthenticated]  # Тільки адміністратори
        return [permission() for permission in permission_classes]



@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """Реєстрація нового користувача"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': {
                'id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'user_type': user.user_type
            },
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    """Вхід користувача"""
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': {
                'id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'user_type': user.user_type
            },
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    """Вихід користувача"""
    try:
        refresh_token = request.data.get('refresh_token')
        if refresh_token:
            token = RefreshToken(refresh_token)
            token.blacklist()
        return Response({"message": "Успішний вихід"}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_current_user(request):
    """Отримати поточного користувача"""
    user = request.user
    return Response({
        'id': user.id,
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'user_type': user.user_type
    })