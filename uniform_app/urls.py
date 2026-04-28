"""
URL patterns for uniform_app.
Maps URLs to view functions.
"""
from django.urls import path
from . import views

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('catalog/', views.catalog, name='catalog'),
    path('fabrics/', views.fabrics, name='fabrics'),
    path('pricing/', views.pricing, name='pricing'),
    path('production/', views.production, name='production'),
    path('comparison/', views.comparison, name='comparison'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('contact/', views.contact, name='contact'),

    # Lead generation
    path('quote/', views.quote_request, name='quote_request'),
    path('quote/success/', views.quote_success, name='quote_success'),
]