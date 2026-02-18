from django.urls import path
from . import views

urlpatterns = [
    # Home and main pages
    path('', views.home, name='home'),
    path('about/', views.about_us, name='about'),
    path('contact/', views.contact_us, name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    path('testimonials/', views.testimonials_view, name='testimonials'),
    path('search/', views.search_products, name='search'),
    
    # Products and categories
    path('categories/', views.CategoryListView.as_view(), name='categories'),
    path('category/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('products/', views.ProductListView.as_view(), name='products'),
    path('product/<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
    
    # Special pages
    path('new-arrivals/', views.new_arrivals, name='new_arrivals'),
    path('sale/', views.sale_items, name='sale'),
    
    # Forms and actions
    path('product-inquiry/', views.product_inquiry, name='product_inquiry'),
    path('newsletter-subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
    
    # Legal pages
    path('terms-and-conditions/', views.terms_conditions, name='terms'),
    path('privacy-policy/', views.privacy_policy, name='privacy'),
]
