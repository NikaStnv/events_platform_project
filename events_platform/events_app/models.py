from django.db import models
from config.constants import EventType, EventStatus, RegistrationStatus
from users_app.models import CustomUsers


class Organizer(models.Model):
    user = models.ForeignKey(CustomUsers, on_delete=models.CASCADE, related_name='organizers')
    name = models.CharField('Name', max_length=200)
    description = models.TextField('Description', blank=True)
    website = models.URLField('Website', blank=True)
    phone = models.CharField('Phone', max_length=20, blank=True)
    email = models.EmailField('Email', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField('Active', default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.user.email})"


class Speaker(models.Model):
    user = models.OneToOneField(CustomUsers, on_delete=models.CASCADE, related_name='speaker')
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='speakers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['user__email', 'user__last_name', 'user__first_name']

    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"
    

class Event(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='events/')
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE, related_name='events')
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    speakers = models.ManyToManyField(Speaker, related_name='events')
    event_status = models.CharField(max_length=20, choices=EventStatus.choices, default=EventStatus.DRAFT)
    event_type = models.CharField(max_length=20, choices=EventType.choices, default=EventType.MEETUP)
    capacity = models.PositiveIntegerField(blank=True, null=True,)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-date']
        indexes = [
            models.Index(fields=['date']),
            models.Index(fields=['event_status']),
        ]

    def __str__(self):
        return f'{self.title} - {self.date.strftime("%Y-%m-%d %H:%M")}'
    

class Registration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    user = models.ForeignKey(CustomUsers, on_delete=models.CASCADE, related_name='registrations')
    registration_date = models.DateTimeField(auto_now_add=True)
    registration_status = models.CharField(max_length=20, choices=RegistrationStatus.choices, default=RegistrationStatus.WAITING_LIST) 
    ticket_sent = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('event', 'user')
        ordering = ['-registration_date']

    def __str__(self):
        return f'{self.user.email} - {self.event.title} - {self.registration_status}'
