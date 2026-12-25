
from django.contrib import admin
from .models import HelpRequest, Resource, Volunteer, ContactMessage


@admin.register(HelpRequest)
class HelpRequestAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'full_name', 'category', 'location',
        'urgency', 'status', 'created_at'
    )
    list_filter = ('status', 'urgency', 'category')
    search_fields = (
        'full_name', 'location', 'contact_number'
    )
    list_editable = ('status',)
    date_hierarchy = 'created_at'


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'name', 'resource_type', 'quantity',
        'location', 'is_available', 'created_at'
    )
    list_filter = (
        'resource_type', 'is_available', 'location'
    )
    search_fields = (
        'name', 'location', 'description'
    )
    list_editable = ('quantity', 'is_available')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)


@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'full_name', 'email', 'phone',
        'skills', 'location', 'availability', 'created_at'
    )
    list_filter = ('availability', 'location')
    search_fields = (
        'full_name', 'email', 'phone', 'location', 'skills'
    )
    list_editable = ('availability',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'full_name', 'email', 'subject', 'created_at'
    )
    search_fields = (
        'full_name', 'email', 'subject', 'message'
    )
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
