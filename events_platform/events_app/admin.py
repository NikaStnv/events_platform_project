from django.contrib import admin
from events_app.models import Organizer, Speaker, Event, Registration

@admin.register(Organizer)
class OrganizerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'is_active', 'created_at')
    search_fields = ('name', 'email')
    list_filter = ('is_active', 'created_at')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {'fields': ('user', 'name', 'description', 'website', 'phone', 'email', 'is_active')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )

@admin.register(Speaker)
class SpeakerAdmin(admin.ModelAdmin):
    list_display = ('user', 'bio', 'is_active', 'created_at')
    search_fields = ('user__email', 'user__first_name', 'user__last_name')
    list_filter = ('is_active', 'created_at')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = ( 
        (None, {'fields': ('user', 'bio', 'photo', 'is_active')}),  
        ('Timestamps', {'fields': ('created_at', 'updated_at')}), 
    )  

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'organizer', 'date', 'event_status', 'event_type', 'is_active', 'created_at')
    search_fields = ('title', 'organizer__name', 'description')
    list_filter = ('event_status', 'event_type', 'is_active', 'date', 'created_at')
    ordering = ('-date',)
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('speakers',)
    fieldsets = (
        (None, {'fields': ('title', 'image', 'organizer', 'description', 'date', 'location', 'speakers', 'event_status', 'event_type', 'capacity', 'is_active')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )   

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('event', 'user', 'registration_date', 'registration_status', 'ticket_sent', 'is_active', 'updated_at')
    search_fields = ('event__title', 'user__email', 'user__first_name', 'user__last_name')
    list_filter = ('registration_status', 'ticket_sent', 'is_active', 'registration_date', 'updated_at')
    ordering = ('-registration_date',)
    readonly_fields = ('registration_date', 'updated_at')
    fieldsets = (
        (None, {'fields': ('event', 'user', 'registration_status', 'ticket_sent', 'is_active')}),
        ('Timestamps', {'fields': ('registration_date', 'updated_at')}),
    )

admin.site.site_header = "Events Platform Admin" 
admin.site.site_title = "Events Platform Admin Portal"
admin.site.index_title = "Welcome to the Events Platform Admin"

# admin.site.register(Organizer, OrganizerAdmin) 
# admin.site.register(Speaker, SpeakerAdmin)
# admin.site.register(Event, EventAdmin)
# admin.site.register(Registration, RegistrationAdmin)    



