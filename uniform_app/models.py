from django.db import models

# Create your models here.

from django.db import models
from django.utils import timezone
 
 
class QuoteRequest(models.Model):
    """
    Model to store bulk uniform quote requests from schools.
    This is the primary lead generation model.
    """
    UNIFORM_TYPE_CHOICES = [
        ('boys', 'Boys Uniform'),
        ('girls', 'Girls Uniform'),
        ('college', 'College Uniform'),
        ('sports', 'Sports Uniform'),
        ('staff', 'Staff Uniform'),
        ('lab', 'Lab Uniform'),
        ('winter', 'Winter Uniform'),
        ('shoes', 'Shoes Collection'),
        ('accessories', 'Accessories'),
        ('complete', 'Complete Uniform Set'),
    ]
 
    FABRIC_CHOICES = [
        ('cotton', 'Pure Cotton'),
        ('poly_cotton', 'Poly Cotton'),
        ('terry_cotton', 'Terry Cotton'),
        ('premium', 'Premium Fabric'),
        ('summer', 'Summer Fabric'),
        ('winter_fabric', 'Winter Fabric'),
    ]
 
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('negotiating', 'Negotiating'),
        ('converted', 'Converted'),
        ('lost', 'Lost'),
    ]
 
    # School Information
    school_name = models.CharField(max_length=200, verbose_name="School/College Name")
    principal_name = models.CharField(max_length=100, verbose_name="Principal/Contact Name")
    contact_number = models.CharField(max_length=15, verbose_name="Contact Number")
    email = models.EmailField(blank=True, null=True, verbose_name="Email Address")
    school_address = models.TextField(blank=True, null=True, verbose_name="School Address")
 
    # Order Details
    number_of_students = models.PositiveIntegerField(verbose_name="Number of Students")
    uniform_type = models.CharField(max_length=50, choices=UNIFORM_TYPE_CHOICES, verbose_name="Uniform Type")
    preferred_fabric = models.CharField(max_length=50, choices=FABRIC_CHOICES, verbose_name="Preferred Fabric")
    special_requirements = models.TextField(blank=True, null=True, verbose_name="Special Requirements")
 
    # Meta
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Status")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Submitted On")
    updated_at = models.DateTimeField(auto_now=True)
 
    class Meta:
        verbose_name = "Quote Request"
        verbose_name_plural = "Quote Requests"
        ordering = ['-created_at']
 
    def __str__(self):
        return f"{self.school_name} - {self.number_of_students} students ({self.created_at.strftime('%d %b %Y')})"
 
 
class ContactMessage(models.Model):
    """
    Model to store general contact form submissions.
    """
    name = models.CharField(max_length=100, verbose_name="Full Name")
    email = models.EmailField(verbose_name="Email Address")
    phone = models.CharField(max_length=15, blank=True, null=True, verbose_name="Phone Number")
    subject = models.CharField(max_length=200, verbose_name="Subject")
    message = models.TextField(verbose_name="Message")
    is_read = models.BooleanField(default=False, verbose_name="Read")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Received On")
 
    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
        ordering = ['-created_at']
 
    def __str__(self):
        return f"{self.name} - {self.subject} ({self.created_at.strftime('%d %b %Y')})"
 
 
class Testimonial(models.Model):
    """
    Model to store school testimonials and reviews.
    """
    school_name = models.CharField(max_length=200, verbose_name="School Name")
    principal_name = models.CharField(max_length=100, verbose_name="Principal Name")
    designation = models.CharField(max_length=100, default="Principal", verbose_name="Designation")
    city = models.CharField(max_length=100, verbose_name="City")
    review = models.TextField(verbose_name="Review Text")
    rating = models.PositiveIntegerField(default=5, verbose_name="Rating (1-5)")
    students_count = models.PositiveIntegerField(blank=True, null=True, verbose_name="Number of Students")
    is_featured = models.BooleanField(default=True, verbose_name="Featured")
    created_at = models.DateTimeField(default=timezone.now)
 
    class Meta:
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"
        ordering = ['-created_at']
 
    def __str__(self):
        return f"{self.school_name} - {self.principal_name}"
 