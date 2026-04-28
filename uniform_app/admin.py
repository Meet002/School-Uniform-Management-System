from django.contrib import admin

# Register your models here.

from django.utils.html import format_html
from .models import QuoteRequest, ContactMessage, Testimonial
 
 
@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    """Admin interface for managing bulk uniform quote requests."""
 
    list_display = [
        'school_name', 'principal_name', 'contact_number',
        'number_of_students', 'uniform_type', 'status', 'created_at'
    ]
    list_filter = ['status', 'uniform_type', 'preferred_fabric', 'created_at']
    search_fields = ['school_name', 'principal_name', 'contact_number', 'email']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['status']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']
 
    fieldsets = (
        ('School Information', {
            'fields': ('school_name', 'principal_name', 'contact_number', 'email', 'school_address')
        }),
        ('Order Details', {
            'fields': ('number_of_students', 'uniform_type', 'preferred_fabric', 'special_requirements')
        }),
        ('Status & Tracking', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )
 
    def get_queryset(self, request):
        return super().get_queryset(request).select_related()
 
 
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin interface for contact form messages."""
 
    list_display = ['name', 'email', 'phone', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject']
    list_editable = ['is_read']
    readonly_fields = ['created_at']
    ordering = ['-created_at']
 
 
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    """Admin interface for client testimonials."""
 
    list_display = ['school_name', 'principal_name', 'city', 'rating', 'is_featured', 'created_at']
    list_filter = ['rating', 'is_featured', 'city']
    search_fields = ['school_name', 'principal_name', 'city']
    list_editable = ['is_featured', 'rating']
    ordering = ['-created_at']
 
 
# Customize admin site headers
admin.site.site_header = "UniformCraft Admin Panel"
admin.site.site_title = "UniformCraft Management"
admin.site.index_title = "School Uniform Business Dashboard"