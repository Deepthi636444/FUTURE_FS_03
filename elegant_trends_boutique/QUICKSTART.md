# Quick Start Guide - Elegant Trends Boutique

## 🚀 Getting Started in 5 Minutes

### Step 1: Open Command Prompt/PowerShell

Navigate to your project folder:
```bash
cd c:\Users\Deept\OneDrive\Desktop\FUTURE_INTERNS\elegant_trends_boutique
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

If you see `(venv)` at the start of your command line, it's activated! ✅

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Setup Database

```bash
python manage.py migrate
```

### Step 5: Create Admin Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create:
- Username (e.g., admin)
- Email (e.g., admin@example.com)
- Password

### Step 6: Run Server

```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

### Step 7: Access the Website

**Website**: http://localhost:8000
**Admin Panel**: http://localhost:8000/admin

---

## 📝 Adding Initial Content

### 1. First, Add Site Settings

1. Go to: http://localhost:8000/admin
2. Login with your superuser credentials
3. Click on "Site Settings"
4. Click "Add Site Settings" and fill in:
   - Business name: Elegant Trends Boutique
   - Business email: your-email@gmail.com
   - Business phone: +91-XXXXXXXXXX
   - Address: Your boutique address
   - WhatsApp: +91-XXXXXXXXXX
   - Social media URLs (Instagram, Facebook)

### 2. Add Categories

1. Go to: http://localhost:8000/admin
2. Click on "Categories"
3. Add categories:
   - **Sarees**
   - **Kurtis**
   - **Western Dresses**
   - **Accessories**

### 3. Add Products

1. Go to: http://localhost:8000/admin
2. Click on "Products"
3. Add products with:
   - Name, Description
   - Price (and Discount Price if on sale)
   - Category
   - Size (e.g., S, M, L, XL)
   - Image upload
   - Mark as "New" or "On Sale" if applicable

### 4. Add Testimonials

1. Go to: http://localhost:8000/admin
2. Click on "Testimonials"
3. Add customer reviews
4. Check "Is Approved" to display on website

---

## 📂 Important Files

| File | Purpose |
|------|---------|
| `manage.py` | Django admin script |
| `requirements.txt` | Python packages needed |
| `db.sqlite3` | Database (auto-created) |
| `settings.py` | Django configuration |
| `models.py` | Database structure |
| `views.py` | Page logic |
| `urls.py` | URL routing |
| `base.html` | Master template |

---

## 🔑 Key Features

✅ **Products Page**: http://localhost:8000/products/
✅ **Categories**: http://localhost:8000/categories/
✅ **Product Detail**: http://localhost:8000/product/[slug]/
✅ **About Page**: http://localhost:8000/about/
✅ **Contact Page**: http://localhost:8000/contact/
✅ **Gallery**: http://localhost:8000/gallery/
✅ **Search**: http://localhost:8000/search/?q=saree
✅ **Admin**: http://localhost:8000/admin/

---

## 🛠️ Common Commands

| Command | Purpose |
|---------|---------|
| `python manage.py runserver` | Start development server |
| `python manage.py migrate` | Apply database changes |
| `python manage.py createsuperuser` | Create admin account |
| `python manage.py makemigrations` | Create database migration |
| `python manage.py shell` | Interactive Django shell |
| `python manage.py test` | Run tests |

---

## 🎨 Customization

### Change Brand Colors

Edit `boutique/static/css/style.css`:
```css
:root {
    --primary-color: #FFB6D9;      /* Pink - Main color */
    --secondary-color: #FFF5E6;    /* Light cream */
    --accent-color: #F4E4D7;       /* Beige */
    --dark-color: #5A5A5A;         /* Dark gray */
}
```

### Add Your Logo

Replace or modify navbar brand in `base.html`:
```html
<a href="{% url 'home' %}" class="navbar-brand">
    <i class="fas fa-diamond"></i> Elegant Trends
</a>
```

### Update Business Info

Go to Admin > Site Settings and update all information.

---

## 📂 Adding Images

1. Create a folder: `boutique/static/images/`
2. Add images there
3. Reference in templates: `{% static 'images/filename.jpg' %}`

Or upload via Admin:
1. Add products/categories in Admin
2. Use the Image field to upload

---

## ⚠️ Troubleshooting

### Virtual Environment Not Activated
Error: `'python' is not recognized`

Solution:
```bash
venv\Scripts\activate
```

### Database Error
Error: `no such table`

Solution:
```bash
python manage.py migrate
```

### Port Already in Use
Error: `Address already in use`

Solution:
```bash
python manage.py runserver 8001
# Now access at http://localhost:8001
```

### Admin password forgotten

Solution:
```bash
python manage.py changepassword admin
```

---

## 🚀 Next Steps

1. **Customize Colors** - Edit style.css
2. **Add Business Info** - Go to Admin > Site Settings
3. **Add Products** - Upload products with images
4. **Add Categories** - Create product categories
5. **Add Testimonials** - Add customer reviews
6. **Test All Pages** - Visit each page to verify

---

## 📦 Production Deployment

When ready to deploy to a live server:

1. Set `DEBUG = False` in settings.py
2. Use PostgreSQL instead of SQLite
3. Configure email settings for production
4. Deploy using Gunicorn + Nginx
5. Enable HTTPS with SSL certificate
6. Use a CDN for static files

---

## 📚 Learning Resources

- Django Official Docs: https://docs.djangoproject.com
- Django Models: https://docs.djangoproject.com/en/4.2/topics/db/models/
- Django Templates: https://docs.djangoproject.com/en/4.2/topics/templates/
- Django Forms: https://docs.djangoproject.com/en/4.2/topics/forms/

---

## 💡 Tips & Best Practices

✅ Always activate virtual environment before working
✅ Use meaningful slugs for products (auto-generated from name)
✅ Always upload product images for best presentation
✅ Test all forms before deployment
✅ Regularly backup your database
✅ Keep Django and dependencies updated

---

## 🎯 For Your Portfolio

Make sure to mention in your project description:
- ✅ Built with Django Framework
- ✅ Responsive design (mobile-friendly)
- ✅ Full-featured e-commerce functionality
- ✅ Admin dashboard for content management
- ✅ Professional UI/UX design
- ✅ Database-driven (SQLite/PostgreSQL)
- ✅ Multi-page application
- ✅ Customer inquiry forms
- ✅ Newsletter subscription
- ✅ Social media integration

---

**Congratulations! Your Elegant Trends Boutique website is ready! 🎉**

For any questions, refer to the README.md file or Django documentation.
