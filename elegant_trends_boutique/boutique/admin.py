from django.contrib import admin
from django.db.models import Count
from .models import (
    Category, Product, Testimonial, 
    ContactInquiry, NewsletterSubscriber, SiteSettings
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'display_order', 'product_count', 'created_at']
    list_editable = ['display_order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    ordering = ['display_order']

    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = 'Products'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'discount_price', 'is_new', 'is_on_sale', 'stock_quantity', 'created_at']
    list_filter = ['category', 'is_new', 'is_on_sale', 'created_at']
    list_editable = ['is_new', 'is_on_sale']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'discount_price')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Inventory', {
            'fields': ('available_sizes', 'stock_quantity')
        }),
        ('Status', {
            'fields': ('is_new', 'is_on_sale')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'rating', 'is_approved', 'created_at']
    list_filter = ['rating', 'is_approved', 'created_at']
    list_editable = ['is_approved']
    search_fields = ['customer_name', 'customer_email']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_replied', 'created_at']
    list_filter = ['is_replied', 'created_at']
    list_editable = ['is_replied']
    search_fields = ['name', 'email', 'subject']
    readonly_fields = ['created_at', 'updated_at', 'name', 'email', 'phone', 'subject', 'message']

    def has_add_permission(self, request):
        return False


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ['email', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    list_editable = ['is_active']
    search_fields = ['email']
    readonly_fields = ['created_at']

    def has_add_permission(self, request):
        return False


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Business Information', {
            'fields': ('business_name', 'business_email', 'business_phone', 'business_whatsapp', 'address', 'opening_hours')
        }),
        ('About', {
            'fields': ('short_bio',)
        }),
        ('Maps & Embeds', {
            'fields': ('google_maps_embed',),
            'classes': ('collapse',)
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'instagram_url', 'instagram_feed_embed'),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
