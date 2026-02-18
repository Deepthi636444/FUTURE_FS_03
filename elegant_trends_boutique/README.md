# Elegant Trends Boutique - Django Web Application

A professional, fully-featured Django e-commerce website for **Elegant Trends Boutique**, specializing in premium ethnic wear, sarees, kurtis, western dresses, and accessories.

## 🎯 Project Overview

**Elegant Trends Boutique** is a modern, elegant boutique website built with Django. It features:

- ✅ Premium product showcase
- ✅ Category-based product organization
- ✅ Product filtering and search
- ✅ Customer testimonials
- ✅ Contact and inquiry forms
- ✅ Newsletter subscription
- ✅ Responsive design (mobile-friendly)
- ✅ WhatsApp integration
- ✅ Social media links
- ✅ Admin dashboard for management

## 📁 Project Structure

```
elegant_trends_boutique/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── db.sqlite3                         # Database (auto-created)
├── elegant_trends/                    # Project settings
│   ├── __init__.py
│   ├── settings.py                   # Django settings
│   ├── urls.py                       # URL routing
│   ├── wsgi.py                       # WSGI configuration
│   └── asgi.py                       # ASGI configuration
├── boutique/                          # Main app
│   ├── migrations/                   # Database migrations
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css            # Custom styling
│   │   ├── js/
│   │   │   └── main.js              # JavaScript functionality
│   │   └── images/                  # Image assets
│   ├── templates/boutique/           # HTML templates
│   │   ├── base.html               # Base template
│   │   ├── index.html              # Home page
│   │   ├── products.html           # All products page
│   │   ├── product_detail.html     # Single product page
│   │   ├── contact.html            # Contact page
│   │   ├── about.html              # About us page
│   │   ├── gallery.html            # Gallery page
│   │   ├── categories.html         # Categories page
│   │   ├── testimonials.html       # Testimonials page
│   │   ├── search_results.html     # Search results
│   │   ├── new_arrivals.html       # New arrivals
│   │   ├── sale.html               # Sale items
│   │   ├── terms.html              # Terms & Conditions
│   │   └── privacy.html            # Privacy Policy
│   ├── models.py                     # Database models
│   ├── views.py                      # View logic
│   ├── forms.py                      # Django forms
│   ├── urls.py                       # App URL routing
│   ├── admin.py                      # Admin configuration
│   ├── apps.py                       # App configuration
│   └── __init__.py
└── .env.example                       # Environment variables example
```

## 🗄️ Database Models

### Models Overview

1. **Category** - Product categories (Sarees, Kurtis, Western Wear, Accessories)
2. **Product** - Individual products with pricing, images, and stock
3. **Testimonial** - Customer reviews and ratings
4. **ContactInquiry** - Contact form submissions
5. **NewsletterSubscriber** - Email subscribers
6. **SiteSettings** - Business information and social media links

## 🎨 Design Features

- **Color Scheme**: Soft pastels (Pink #FFB6D9, Beige #FFF5E6, Cream #F4E4D7)
- **Typography**: Poppins font family for modern elegance
- **Responsive Design**: Mobile-first approach
- **Interactive Elements**: Smooth animations and transitions
- **Professional Layout**: Clean grid system

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- Virtual environment

### Installation Steps

1. **Create Virtual Environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # macOS/Linux
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup Environment Variables**
   ```bash
   copy .env.example .env
   # Edit .env with your settings
   ```

4. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create Superuser (Admin)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect Static Files**
   ```bash
   python manage.py collectstatic --noinput
   ```

7. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

8. **Access the Application**
   - Website: http://localhost:8000
   - Admin: http://localhost:8000/admin

## 📋 Features

### Home Page
- Hero section with call-to-action
- Featured categories
- New arrivals showcase
- Limited offers banner
- Customer testimonials
- Newsletter subscription form

### Products Management
- Browse all products
- Filter by category
- Price range filtering
- Sort by newest, price, name
- Product detail view with related products
- Product inquiry form
- Stock availability display

### Categories
- All available categories
- Category-specific product listings
- Category descriptions

### Gallery
- Visual showcase of products
- Click to view product details

### Testimonials
- Customer reviews with ratings
- Profile images
- Testimonial submission form

### Contact & Support
- Contact form with validation
- Business information display
- Google Maps integration (embed code)
- WhatsApp integration
- Direct contact links

### User Features
- Product wishlist
- Newsletter subscription
- Product inquiry form
- Customer reviews

### Admin Features
- Full product management
- Category management
- Testimonial approval system
- Contact inquiry tracking
- Newsletter subscriber management
- Site-wide settings configuration

## 🔧 Configuration

### Django Settings

Key configurations in `elegant_trends/settings.py`:

```python
# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Email Configuration (for contact forms)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
# Update with actual SMTP settings for production
```

### Adding Products

1. Go to `/admin/`
2. Login with superuser credentials
3. Click on "Products"
4. Click "Add Product"
5. Fill in details:
   - Name, Description
   - Category, Price
   - Discount Price (optional)
   - Image
   - Available sizes
   - Stock quantity
   - Mark as New/On Sale

### Adding Categories

1. Go to `/admin/`
2. Click on "Categories"
3. Click "Add Category"
4. Fill in:
   - Name, Description
   - Display order
   - Category image (optional)

### Managing Site Settings

1. Go to `/admin/`
2. Click on "Site Settings"
3. Edit business information:
   - Business name, email, phone
   - Address, opening hours
   - Social media links
   - Google Maps embed code
   - WhatsApp number
   - Short bio

## 📱 Responsive Breakpoints

- **Desktop**: 1200px and above
- **Tablet**: 768px to 1199px
- **Mobile**: Below 768px

## 🔐 Security Features

- CSRF protection
- Password validation
- Input sanitization
- Email verification (optional)
- Admin authentication required

## 🌟 Special Pages

- **Home** - Main landing page
- **Products** - Browse all products with advanced filtering
- **New Arrivals** - Highlight new items
- **Limited Offers** - Sale items with special banner
- **Categories** - Browse by category
- **Gallery** - Visual product showcase
- **Testimonials** - Customer reviews
- **About Us** - Business story and mission
- **Contact** - Contact form and business info
- **Search** - Full-text product search

## 🛠️ Development

### Creating Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Running Tests

```bash
python manage.py test
```

### Static Files in Production

```bash
python manage.py collectstatic
```

## 📦 Dependencies

- **Django** 4.2.8 - Web framework
- **Pillow** 10.0.0 - Image handling
- **python-dotenv** 1.0.0 - Environment variables

## 🌐 Deployment

### For Production:

1. Set `DEBUG = False` in settings.py
2. Add domain to `ALLOWED_HOSTS`
3. Generate a secure `SECRET_KEY`
4. Configure proper email settings
5. Use PostgreSQL instead of SQLite
6. Set up static file serving (WhiteNoise, S3, etc.)
7. Enable HTTPS
8. Use a production WSGI server (Gunicorn, Uvicorn)

### Example Deployment with Heroku:

```bash
heroku create your-app-name
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

## 📞 Contact & Support

For customer inquiries, integrate with:
- **Email**: Configure SMTP in settings.py
- **WhatsApp**: Direct link format: `https://wa.me/[PHONE_NUMBER]`
- **Phone**: Direct call links in footer

## 📄 Legal Pages

- **Terms & Conditions** - Use terms and disclaimers
- **Privacy Policy** - Data usage and collection

## 🎓 Tutorial Integration

This project is perfect for:
- Portfolio projects
- Internship submissions
- E-commerce learning
- Django web development practices
- Responsive web design
- Database design patterns

## 📝 License

This project is for educational and portfolio purposes.

## 🤝 Contributing

Feel free to fork, modify, and use this project for your learning and professional purposes.

---

**Made with ❤️ for Elegant Trends Boutique**

Last Updated: February 2026
