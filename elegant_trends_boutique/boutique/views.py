from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, TemplateView
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Q
from .models import (
    Product, Category, Testimonial, 
    ContactInquiry, NewsletterSubscriber, SiteSettings
)
from .forms import ContactInquiryForm, NewsletterForm, ProductInquiryForm


def home(request):
    """Home page view"""
    categories = Category.objects.all()[:6]
    new_products = Product.objects.filter(is_new=True)[:8]
    sale_products = Product.objects.filter(is_on_sale=True)[:4]
    testimonials = Testimonial.objects.filter(is_approved=True)[:4]
    
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    context = {
        'categories': categories,
        'new_products': new_products,
        'sale_products': sale_products,
        'testimonials': testimonials,
        'site_settings': site_settings,
    }
    return render(request, 'boutique/index.html', context)


class CategoryListView(ListView):
    """Display all product categories"""
    model = Category
    context_object_name = 'categories'
    template_name = 'boutique/categories.html'
    paginate_by = 12


class CategoryDetailView(DetailView):
    """Display products in a specific category"""
    model = Category
    context_object_name = 'category'
    template_name = 'boutique/category_products.html'
    slug_field = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = self.get_object()
        context['products'] = category.products.all()
        context['all_categories'] = Category.objects.all()
        return context


class ProductListView(ListView):
    """Display all products with filtering"""
    model = Product
    context_object_name = 'products'
    template_name = 'boutique/products.html'
    paginate_by = 12

    def get_queryset(self):
        queryset = Product.objects.all()
        
        # Search functionality
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query)
            )
        
        # Category filter
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        # Price filter
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')
        
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        # Display options
        sort_by = self.request.GET.get('sort_by')
        if sort_by == 'price_low':
            queryset = queryset.order_by('price')
        elif sort_by == 'price_high':
            queryset = queryset.order_by('-price')
        elif sort_by == 'newest':
            queryset = queryset.order_by('-created_at')
        elif sort_by == 'name':
            queryset = queryset.order_by('name')
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['search_query'] = self.request.GET.get('search', '')
        return context


class ProductDetailView(DetailView):
    """Display product details"""
    model = Product
    context_object_name = 'product'
    template_name = 'boutique/product_detail.html'
    slug_field = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.get_object()
        context['related_products'] = Product.objects.filter(
            category=product.category
        ).exclude(id=product.id)[:4]
        context['inquiry_form'] = ProductInquiryForm()
        context['product_sizes'] = [
            size.strip() for size in product.available_sizes.split(',')
        ] if product.available_sizes else []
        return context


def about_us(request):
    """About Us page"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    context = {
        'site_settings': site_settings,
    }
    return render(request, 'boutique/about.html', context)


def contact_us(request):
    """Contact Us page"""
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    if request.method == 'POST':
        form = ContactInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save()
            messages.success(request, 'Thank you for your inquiry! We will contact you soon.')
            
            # Send notification email
            try:
                send_mail(
                    f'New Contact Inquiry from {inquiry.name}',
                    f'Name: {inquiry.name}\nEmail: {inquiry.email}\nPhone: {inquiry.phone}\n\nSubject: {inquiry.subject}\n\nMessage: {inquiry.message}',
                    settings.DEFAULT_FROM_EMAIL,
                    [site_settings.business_email if site_settings else settings.DEFAULT_FROM_EMAIL],
                    fail_silently=True,
                )
            except:
                pass
            
            return redirect('contact')
    else:
        form = ContactInquiryForm()
    
    context = {
        'form': form,
        'site_settings': site_settings,
    }
    return render(request, 'boutique/contact.html', context)


def product_inquiry(request):
    """Handle product inquiry via AJAX"""
    if request.method == 'POST':
        form = ProductInquiryForm(request.POST)
        if form.is_valid():
            # Save to database
            inquiry = ContactInquiry.objects.create(
                name=form.cleaned_data['customer_name'],
                email=form.cleaned_data['customer_email'],
                phone=form.cleaned_data['phone'],
                subject=f"Product Inquiry: {form.cleaned_data['product_name']}",
                message=f"Type: {form.cleaned_data['inquiry_type']}\n\n{form.cleaned_data['message']}"
            )
            
            messages.success(request, 'Thank you! We will get back to you soon.')
            return redirect('home')
    
    messages.error(request, 'Please fill the form correctly.')
    return redirect('home')


def gallery(request):
    """Gallery page - showcase all products"""
    products = Product.objects.all()[:20]
    context = {
        'products': products,
    }
    return render(request, 'boutique/gallery.html', context)


def testimonials_view(request):
    """Testimonials page"""
    testimonials = Testimonial.objects.filter(is_approved=True)
    context = {
        'testimonials': testimonials,
    }
    return render(request, 'boutique/testimonials.html', context)


def newsletter_subscribe(request):
    """Handle newsletter subscription"""
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Successfully subscribed to our newsletter!')
            except:
                messages.info(request, 'You are already subscribed.')
    
    return redirect(request.META.get('HTTP_REFERER', 'home'))


def search_products(request):
    """Search products"""
    query = request.GET.get('q', '')
    products = []
    
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )[:20]
    
    context = {
        'products': products,
        'search_query': query,
        'categories': Category.objects.all(),
    }
    return render(request, 'boutique/search_results.html', context)


def terms_conditions(request):
    """Terms and Conditions page"""
    return render(request, 'boutique/terms.html')


def privacy_policy(request):
    """Privacy Policy page"""
    return render(request, 'boutique/privacy.html')


def new_arrivals(request):
    """New Arrivals page"""
    products = Product.objects.filter(is_new=True)
    context = {
        'products': products,
        'page_title': 'New Arrivals',
    }
    return render(request, 'boutique/new_arrivals.html', context)


def sale_items(request):
    """Sale Items page"""
    products = Product.objects.filter(is_on_sale=True)
    context = {
        'products': products,
        'page_title': 'Limited Offers',
    }
    return render(request, 'boutique/sale.html', context)
