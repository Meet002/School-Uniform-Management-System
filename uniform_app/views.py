
# Create your views here.

"""
Views for School Uniform Manufacturing Website.
Handles all page rendering and form submissions.
"""
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse

from .froms import QuoteRequestForm,ContactForm, PricingCalculatorForm
from .models import Testimonial


def home(request):
    """
    Home page - Main landing page with hero banner, features, stats.
    """
    context = {
        'page_title': 'Premium School Uniform Manufacturer | Direct Factory Price',
        'meta_description': 'India\'s trusted school uniform manufacturer. Bulk orders for schools & colleges. Direct factory pricing, custom designs, MOQ 50 sets.',
    }
    return render(request, 'uniform_app/home.html', context)


def about(request):
    """
    About Us page - Company story, mission, manufacturing strength.
    """
    context = {
        'page_title': 'About Us | Established Uniform Manufacturer Since 2005',
        'stats': [
            {'number': '500+', 'label': 'Schools Served', 'icon': 'bi-building'},
            {'number': '2L+', 'label': 'Uniforms Delivered', 'icon': 'bi-bag-check'},
            {'number': '18+', 'label': 'Years Experience', 'icon': 'bi-calendar-check'},
            {'number': '15K', 'label': 'Monthly Capacity', 'icon': 'bi-graph-up'},
        ],
    }
    return render(request, 'uniform_app/about.html', context)


def catalog(request):
    """
    Product Catalog page - All uniform categories.
    """
    # Product catalog data
    products = [
        {
            'id': 1,
            'name': 'Boys School Uniform',
            'category': 'boys',
            'fabric': 'Poly Cotton / Terry Cotton',
            'colors': 'White, Grey, Sky Blue, Navy',
            'moq': '100 Sets',
            'description': 'Durable, comfortable boys uniforms with crisp finish. Available in shirt+pant combinations with school branding.',
            'badge': 'Most Popular',
            'badge_color': 'primary',
            'icon': '👦',
        },
        {
            'id': 2,
            'name': 'Girls School Uniform',
            'category': 'girls',
            'fabric': 'Cotton / Poly Cotton',
            'colors': 'White, Sky Blue, Checks, Pinafore',
            'moq': '100 Sets',
            'description': 'Elegant, modest girls uniforms in skirt, salwar, or pinafore styles. Easy-wash, shape-retaining fabrics.',
            'badge': 'Best Seller',
            'badge_color': 'success',
            'icon': '👧',
        },
        {
            'id': 3,
            'name': 'College Uniform',
            'category': 'college',
            'fabric': 'Premium Cotton Blend',
            'colors': 'Custom as per institution',
            'moq': '50 Sets',
            'description': 'Professional college uniforms for engineering, medical, management institutes. Formal and semi-formal styles.',
            'badge': 'Custom Design',
            'badge_color': 'info',
            'icon': '🎓',
        },
        {
            'id': 4,
            'name': 'Sports Uniform',
            'category': 'sports',
            'fabric': 'Dry-Fit / Micro Fiber',
            'colors': 'Team Colors Available',
            'moq': '50 Sets',
            'description': 'High-performance sports uniforms - track suits, PT kits, cricket, football, basketball jerseys with name printing.',
            'badge': 'Performance Fabric',
            'badge_color': 'warning',
            'icon': '⚽',
        },
        {
            'id': 5,
            'name': 'Staff Uniform',
            'category': 'staff',
            'fabric': 'Premium Cotton / Formal Fabric',
            'colors': 'Professional Shades',
            'moq': '25 Sets',
            'description': 'Smart, professional uniforms for teaching and non-teaching staff. Creates institutional identity and discipline.',
            'badge': 'Professional',
            'badge_color': 'dark',
            'icon': '👔',
        },
        {
            'id': 6,
            'name': 'Lab / Safety Uniform',
            'category': 'lab',
            'fabric': 'Anti-Static / Cotton',
            'colors': 'White, Light Blue',
            'moq': '50 Pieces',
            'description': 'Lab coats and safety uniforms for science labs, medical colleges, and vocational courses. Anti-static options available.',
            'badge': 'Safety Certified',
            'badge_color': 'secondary',
            'icon': '🥼',
        },
        {
            'id': 7,
            'name': 'Winter Uniform',
            'category': 'winter',
            'fabric': 'Wool Blend / Fleece',
            'colors': 'Navy, Dark Grey, Maroon',
            'moq': '100 Pieces',
            'description': 'Warm, stylish winter uniforms - blazers, sweaters, cardigans, and jackets with school logo embroidery.',
            'badge': 'Warm & Durable',
            'badge_color': 'danger',
            'icon': '🧥',
        },
        {
            'id': 8,
            'name': 'School Shoes',
            'category': 'shoes',
            'fabric': 'Genuine Leather / PU',
            'colors': 'Black, White',
            'moq': '100 Pairs',
            'description': 'Comfortable, durable school shoes in genuine leather and PU options. Anti-slip sole, ISI marked quality.',
            'badge': 'ISI Marked',
            'badge_color': 'primary',
            'icon': '👟',
        },
        {
            'id': 9,
            'name': 'Accessories & Add-ons',
            'category': 'accessories',
            'fabric': 'Various Materials',
            'colors': 'School Colors',
            'moq': '100 Pieces',
            'description': 'Complete uniform accessories - ties, belts, socks, badges, name tags, school bags, and water bottles.',
            'badge': 'Complete Set',
            'badge_color': 'info',
            'icon': '🎒',
        },
    ]

    context = {
        'page_title': 'School Uniform Catalog | All Types & Categories',
        'products': products,
    }
    return render(request, 'uniform_app/catalog.html', context)


def fabrics(request):
    """
    Fabric Selection page - All fabric types with quality parameters.
    """
    fabric_list = [
        {
            'name': 'Pure Cotton',
            'key': 'cotton',
            'icon': '🌿',
            'tagline': 'Breathable & Natural',
            'comfort': 95,
            'durability': 75,
            'wash_quality': 85,
            'color_stability': 80,
            'price_range': '₹180 – ₹250 / meter',
            'best_for': 'Summer uniforms, daily wear',
            'description': 'Natural cotton fiber, highly breathable and skin-friendly. Ideal for hot and humid Indian climate. Easy to iron with a crisp finish.',
            'color': '#2e7d32',
        },
        {
            'name': 'Poly Cotton',
            'key': 'poly_cotton',
            'icon': '⚡',
            'tagline': 'Durable & Economical',
            'comfort': 80,
            'durability': 90,
            'wash_quality': 92,
            'color_stability': 90,
            'price_range': '₹120 – ₹180 / meter',
            'best_for': 'Most popular choice for schools',
            'description': 'Blend of polyester and cotton offering the best of both worlds. Wrinkle-resistant, color-fast, and very durable for daily school wear.',
            'color': '#1565c0',
        },
        {
            'name': 'Terry Cotton',
            'key': 'terry_cotton',
            'icon': '🛡️',
            'tagline': 'Heavy Duty & Long-Lasting',
            'comfort': 78,
            'durability': 97,
            'wash_quality': 95,
            'color_stability': 95,
            'price_range': '₹150 – ₹200 / meter',
            'best_for': 'Sports & rough-use uniforms',
            'description': 'Thick, sturdy fabric built for intense use. Maintains shape even after hundreds of washes. Preferred for boys uniforms and sports wear.',
            'color': '#6a1b9a',
        },
        {
            'name': 'Premium Fabric',
            'key': 'premium',
            'icon': '👑',
            'tagline': 'Luxury Feel & Look',
            'comfort': 98,
            'durability': 88,
            'wash_quality': 90,
            'color_stability': 93,
            'price_range': '₹250 – ₹400 / meter',
            'best_for': 'College & formal uniforms',
            'description': 'High-end fabric blends for premium institutions. Superior sheen, excellent drape, and a professional finish that elevates institutional image.',
            'color': '#b71c1c',
        },
        {
            'name': 'Summer Fabric',
            'key': 'summer',
            'icon': '☀️',
            'tagline': 'Cool & Lightweight',
            'comfort': 97,
            'durability': 72,
            'wash_quality': 82,
            'color_stability': 78,
            'price_range': '₹100 – ₹160 / meter',
            'best_for': 'Warm climate schools',
            'description': 'Ultra-light, airy fabric designed specifically for Indian summers. Moisture-wicking properties keep students cool and comfortable all day.',
            'color': '#e65100',
        },
        {
            'name': 'Winter Fabric',
            'key': 'winter',
            'icon': '❄️',
            'tagline': 'Warm & Cozy',
            'comfort': 92,
            'durability': 85,
            'wash_quality': 78,
            'color_stability': 85,
            'price_range': '₹300 – ₹500 / meter',
            'best_for': 'Blazers, sweaters, jackets',
            'description': 'Wool blends and fleece fabrics for winter uniforms. Excellent insulation while maintaining a professional, smart appearance.',
            'color': '#37474f',
        },
    ]

    context = {
        'page_title': 'Fabric Selection Guide | Quality Fabrics for School Uniforms',
        'fabrics': fabric_list,
    }
    return render(request, 'uniform_app/fabrics.html', context)


def pricing(request):
    """
    Pricing Estimation page - Interactive pricing calculator.
    """
    form = PricingCalculatorForm(request.POST or None)
    estimated_price = None
    price_breakdown = None

    # Pricing matrix (base price per student in INR)
    pricing_matrix = {
        'boys': {'cotton': 850, 'poly_cotton': 620, 'terry_cotton': 720, 'premium': 1100},
        'girls': {'cotton': 900, 'poly_cotton': 680, 'terry_cotton': 750, 'premium': 1150},
        'college': {'cotton': 950, 'poly_cotton': 750, 'terry_cotton': 820, 'premium': 1300},
        'sports': {'cotton': 600, 'poly_cotton': 480, 'terry_cotton': 550, 'premium': 750},
        'complete': {'cotton': 2200, 'poly_cotton': 1700, 'terry_cotton': 1900, 'premium': 2800},
    }

    if request.method == 'POST' and form.is_valid():
        students = form.cleaned_data['number_of_students']
        uniform = form.cleaned_data['uniform_type']
        fabric = form.cleaned_data['fabric_type']

        base_price = pricing_matrix.get(uniform, {}).get(fabric, 700)

        # Bulk discount tiers
        if students >= 1000:
            discount = 0.20
            tier = 'Enterprise (1000+ students)'
        elif students >= 500:
            discount = 0.15
            tier = 'Large School (500-999 students)'
        elif students >= 200:
            discount = 0.10
            tier = 'Medium School (200-499 students)'
        elif students >= 100:
            discount = 0.05
            tier = 'Standard (100-199 students)'
        else:
            discount = 0.0
            tier = 'Starter (50-99 students)'

        total_before_discount = base_price * students
        discount_amount = total_before_discount * discount
        total_after_discount = total_before_discount - discount_amount

        price_breakdown = {
            'students': students,
            'base_price_per_student': base_price,
            'tier': tier,
            'discount_percent': int(discount * 100),
            'total_before': total_before_discount,
            'discount_amount': discount_amount,
            'total_after': total_after_discount,
            'price_per_student_final': total_after_discount / students,
        }
        estimated_price = total_after_discount

    context = {
        'page_title': 'Pricing Estimation | Bulk Uniform Price Calculator',
        'form': form,
        'estimated_price': estimated_price,
        'price_breakdown': price_breakdown,
    }
    return render(request, 'uniform_app/pricing.html', context)


def production(request):
    """
    Production Process page - Step-by-step manufacturing overview.
    """
    steps = [
        {
            'number': '01',
            'title': 'Fabric Selection & Sourcing',
            'description': 'We source premium fabrics from certified mills. Each lot is tested for color fastness, shrinkage, and thread count before acceptance.',
            'icon': 'bi-layers',
            'color': '#1565c0',
        },
        {
            'number': '02',
            'title': 'Design & Pattern Making',
            'description': 'Experienced pattern masters create precise cutting patterns based on school specifications. School logo placement is carefully planned.',
            'icon': 'bi-rulers',
            'color': '#6a1b9a',
        },
        {
            'number': '03',
            'title': 'Cutting',
            'description': 'Industrial cutting machines ensure consistent sizing across all pieces. Computer-aided cutting minimizes fabric wastage by up to 15%.',
            'icon': 'bi-scissors',
            'color': '#b71c1c',
        },
        {
            'number': '04',
            'title': 'Stitching & Embroidery',
            'description': '200+ skilled tailors on industrial sewing machines. Logo embroidery with computerized machines ensures pixel-perfect accuracy every time.',
            'icon': 'bi-gear',
            'color': '#2e7d32',
        },
        {
            'number': '05',
            'title': 'Quality Inspection',
            'description': 'Three-stage quality check: post-cutting, post-stitching, and pre-packing. Zero-defect policy with 100% inspection of every piece.',
            'icon': 'bi-shield-check',
            'color': '#e65100',
        },
        {
            'number': '06',
            'title': 'Finishing & Ironing',
            'description': 'Steam pressing for crisp, professional finish. Heat-press logo application where required. Spot cleaning for any marks.',
            'icon': 'bi-star',
            'color': '#c62828',
        },
        {
            'number': '07',
            'title': 'Packing & Labeling',
            'description': 'Size-wise sorting and professional packing in branded bags. Class/section wise packing available on request for easy distribution.',
            'icon': 'bi-box-seam',
            'color': '#0277bd',
        },
        {
            'number': '08',
            'title': 'Delivery',
            'description': 'Pan-India delivery via trusted logistics partners. School premises delivery available. Track your order in real-time.',
            'icon': 'bi-truck',
            'color': '#1b5e20',
        },
    ]

    context = {
        'page_title': 'Our Manufacturing Process | Factory Tour',
        'steps': steps,
    }
    return render(request, 'uniform_app/production.html', context)


def comparison(request):
    """
    Direct Factory vs Shopkeeper comparison page.
    """
    context = {
        'page_title': 'Why Buy Direct From Factory | Save 30-40% on School Uniforms',
    }
    return render(request, 'uniform_app/comparison.html', context)


def testimonials(request):
    """
    Testimonials page - School reviews and success stories.
    """
    # Use DB testimonials if available, otherwise use hardcoded ones
    db_testimonials = Testimonial.objects.filter(is_featured=True)

    hardcoded_testimonials = [
        {
            'school_name': 'Delhi Public School, Ahmedabad',
            'principal_name': 'Dr. Priya Sharma',
            'designation': 'Principal',
            'city': 'Ahmedabad, Gujarat',
            'review': 'We have been ordering uniforms from UniformCraft for 5 years now. The quality is consistently excellent and delivery is always on time before school reopening. The bulk pricing is far better than local suppliers.',
            'rating': 5,
            'students_count': 1800,
            'initials': 'PS',
        },
        {
            'school_name': 'St. Xavier\'s College',
            'principal_name': 'Fr. Thomas Mathew',
            'designation': 'Director',
            'city': 'Surat, Gujarat',
            'review': 'The customization options are outstanding. Our college uniform with specific color combinations and embroidered logos came out perfectly. The team was very professional and accommodating.',
            'rating': 5,
            'students_count': 950,
            'initials': 'TM',
        },
        {
            'school_name': 'Kendriya Vidyalaya Sector 14',
            'principal_name': 'Shri. R.K. Verma',
            'designation': 'Principal',
            'city': 'Gandhinagar, Gujarat',
            'review': 'Ordered 600 sets of summer uniforms. Received within the committed timeline. Quality check was thorough - very few minor issues which were resolved promptly. Highly recommended for government schools.',
            'rating': 5,
            'students_count': 600,
            'initials': 'RV',
        },
        {
            'school_name': 'Bright Future International School',
            'principal_name': 'Mrs. Anita Patel',
            'designation': 'Managing Director',
            'city': 'Vadodara, Gujarat',
            'review': 'Switching from our local supplier to UniformCraft was one of the best decisions. We saved approximately 28% on costs and the quality improved significantly. Parents are very happy with the durability.',
            'rating': 5,
            'students_count': 1200,
            'initials': 'AP',
        },
        {
            'school_name': 'Nalanda International School',
            'principal_name': 'Dr. Suresh Menon',
            'designation': 'Principal & CEO',
            'city': 'Rajkot, Gujarat',
            'review': 'The sports uniform collection is excellent. Track suits, PT kits, and team jerseys - everything delivered with proper size chart and replacement support. The fabric quality is top-notch for active wear.',
            'rating': 5,
            'students_count': 800,
            'initials': 'SM',
        },
        {
            'school_name': 'Government Model Higher Secondary',
            'principal_name': 'Shri. Kiran Desai',
            'designation': 'Headmaster',
            'city': 'Bhavnagar, Gujarat',
            'review': 'Even for our government school budget, UniformCraft provided the best value. The poly-cotton uniforms are durable and the kids love wearing them. We plan to continue this partnership.',
            'rating': 4,
            'students_count': 450,
            'initials': 'KD',
        },
    ]

    context = {
        'page_title': 'Client Testimonials | What Schools Say About Us',
        'db_testimonials': db_testimonials,
        'hardcoded_testimonials': hardcoded_testimonials,
        'success_stats': [
            {'number': '500+', 'label': 'Schools Trust Us'},
            {'number': '98%', 'label': 'Satisfaction Rate'},
            {'number': '₹2Cr+', 'label': 'Value Delivered'},
            {'number': '4.9/5', 'label': 'Average Rating'},
        ],
    }
    return render(request, 'uniform_app/testimonials.html', context)


def contact(request):
    """
    Contact page with contact form.
    """
    form = ContactForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(
                request,
                '✅ Your message has been received! Our team will contact you within 24 hours.'
            )
            return redirect('contact')
        else:
            messages.error(request, '❌ Please correct the errors below.')

    context = {
        'page_title': 'Contact Us | Reach Our Sales Team',
        'form': form,
    }
    return render(request, 'uniform_app/contact.html', context)


def quote_request(request):
    """
    Quote Request page - Primary lead generation form.
    Saves data to database and shows confirmation.
    """
    form = QuoteRequestForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            quote = form.save()
            messages.success(
                request,
                f'🎉 Thank you, {quote.school_name}! Your quote request has been submitted successfully. '
                f'Our sales team will call you within 2 hours. Reference ID: #QR{quote.id:04d}'
            )
            return redirect('quote_success')
        else:
            messages.error(request, '❌ Please correct the highlighted errors and resubmit.')

    context = {
        'page_title': 'Request a Bulk Uniform Quote | Free Consultation',
        'form': form,
    }
    return render(request, 'uniform_app/quote_request.html', context)


def quote_success(request):
    """
    Quote submission success page.
    """
    context = {
        'page_title': 'Quote Submitted Successfully!',
    }
    return render(request, 'uniform_app/quote_success.html', context)