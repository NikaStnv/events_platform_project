from rest_framework import serializers
from events_app.models import Event, Speaker, Registration, Organizer
from users_app.models import CustomUsers
from django.contrib.auth import authenticate
from users_app.models import CustomUsers
from config.constants import ValidationErrors


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUsers
        fields = ['id', 'email', 'first_name', 'last_name', 'phone', 'date_of_birth', 'user_type', 'created_at', 'updated_at', 'is_active']


class SpeakerSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True) # nested representation
    
    class Meta:
        model = Speaker
        fields = ['id', 'user', 'bio', 'photo', 'created_at', 'updated_at', 'is_active']  


class OrganizerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Organizer
        fields = ['id', 'user', 'name', 'description', 'website', 'phone', 'email', 'created_at', 'updated_at', 'is_active']
    
    
class EventSerializer(serializers.ModelSerializer):
    speakers = SpeakerSerializer(many=True, read_only=True)    # nested representation
    organizer = OrganizerSerializer(read_only=True)  # nested representation 

    class Meta:
        model = Event
        fields = [
            'id', 'title', 'image', 'organizer', 'description', 'date',
            'location', 'speakers', 'event_status', 'event_type', 'capacity',
            'created_at', 'updated_at', 'is_active'
        ]

class RegistrationSerializer(serializers.ModelSerializer):
    event = EventSerializer(read_only=True)  # nested representation
    user = UserSerializer(read_only=True)  # nested representation
    
    class Meta:
        model = Registration
        fields = [
            'id', 'event', 'user', 'registration_date',
            'registration_status', 'ticket_sent', 'is_active', 'updated_at'
        ]


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUsers
        fields = ['email', 'first_name', 'last_name', 'phone', 'password', 'password_confirm']

    def validate_email(self, value):
        if CustomUsers.objects.filter(email=value).exists():
            raise serializers.ValidationError(ValidationErrors.USER_EMAIL_EXIST)
        return value

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({"password_confirm": "Паролі не співпадають"})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = CustomUsers.objects.create_user(**validated_data)
        return user

class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        if email and password:
            user = authenticate(username=email, password=password)
            if not user:
                raise serializers.ValidationError(ValidationErrors.UNCORRECT_EMAIL_OR_PASSWORD)
            if not user.is_active:
                raise serializers.ValidationError(ValidationErrors.USER_NOT_ACTIVE )
            attrs['user'] = user
            return attrs
        raise serializers.ValidationError(ValidationErrors.NEED_EMAIL_AND_PASSWORD)