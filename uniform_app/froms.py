"""
Forms for School Uniform Manufacturing Website.
Handles quote requests and contact form submissions.
"""
from django import forms
from .models import QuoteRequest, ContactMessage


class QuoteRequestForm(forms.ModelForm):
    """
    Primary lead generation form for bulk uniform orders.
    """
    class Meta:
        model = QuoteRequest
        fields = [
            'school_name', 'principal_name', 'contact_number', 'email',
            'school_address', 'number_of_students', 'uniform_type',
            'preferred_fabric', 'special_requirements'
        ]
        widgets = {
            'school_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. St. Mary\'s High School',
            }),
            'principal_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Dr. Rajesh Sharma',
            }),
            'contact_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. +91 97242 80657',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'principal@school.edu.in',
            }),
            'school_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Full school address',
            }),
            'number_of_students': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 500',
                'min': 50,
            }),
            'uniform_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'preferred_fabric': forms.Select(attrs={
                'class': 'form-select',
            }),
            'special_requirements': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any specific color, logo embroidery, custom design requirements...',
            }),
        }
        labels = {
            'school_name': 'School / College Name *',
            'principal_name': 'Principal / Contact Name *',
            'contact_number': 'Contact Number *',
            'email': 'Email Address',
            'school_address': 'School Address',
            'number_of_students': 'Number of Students *',
            'uniform_type': 'Uniform Type Required *',
            'preferred_fabric': 'Preferred Fabric *',
            'special_requirements': 'Special Requirements / Custom Notes',
        }

    def clean_contact_number(self):
        """Validate contact number."""
        phone = self.cleaned_data.get('contact_number', '')
        digits = ''.join(filter(str.isdigit, phone))
        if len(digits) < 10:
            raise forms.ValidationError("Please enter a valid 10-digit phone number.")
        return phone

    def clean_number_of_students(self):
        """Validate minimum order quantity."""
        count = self.cleaned_data.get('number_of_students')
        if count and count < 50:
            raise forms.ValidationError("Minimum order is for 50 students. For smaller quantities, please contact us directly.")
        return count


class ContactForm(forms.ModelForm):
    """
    General contact form for inquiries.
    """
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Full Name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your@email.com',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+91 98765 43210',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'What is this regarding?',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Please describe your requirement in detail...',
            }),
        }


class PricingCalculatorForm(forms.Form):
    """
    Frontend pricing estimation form (no DB save needed).
    """
    UNIFORM_CHOICES = [
        ('', '-- Select Uniform Type --'),
        ('boys', 'Boys Uniform (Shirt + Pant)'),
        ('girls', 'Girls Uniform (Shirt + Skirt/Salwar)'),
        ('college', 'College Uniform'),
        ('sports', 'Sports Uniform (Track Suit)'),
        ('complete', 'Complete Set (All Uniforms)'),
    ]

    FABRIC_CHOICES = [
        ('', '-- Select Fabric --'),
        ('cotton', 'Pure Cotton (Premium)'),
        ('poly_cotton', 'Poly Cotton (Standard)'),
        ('terry_cotton', 'Terry Cotton (Durable)'),
        ('premium', 'Premium Blend'),
    ]

    number_of_students = forms.IntegerField(
        min_value=50,
        widget=forms.NumberInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'e.g. 300',
        }),
        label='Number of Students'
    )
    uniform_type = forms.ChoiceField(
        choices=UNIFORM_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select form-select-lg'}),
        label='Uniform Type'
    )
    fabric_type = forms.ChoiceField(
        choices=FABRIC_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select form-select-lg'}),
        label='Fabric Type'
    )