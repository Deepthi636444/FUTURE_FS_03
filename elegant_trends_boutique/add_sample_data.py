import os
import django
from django.utils.text import slugify

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elegant_trends.settings')
django.setup()

from boutique.models import Category, Product

# Clear existing data
print("Clearing existing products and categories...")
Product.objects.all().delete()
Category.objects.all().delete()

# Add Categories
print("Adding categories...")
categories_data = [
    {
        'name': 'Sarees',
        'description': 'Traditional and contemporary sarees for all occasions',
        'slug': 'sarees'
    },
    {
        'name': 'Kurtis',
        'description': 'Stylish and comfortable kurtis for everyday wear',
        'slug': 'kurtis'
    },
    {
        'name': 'Western Dresses',
        'description': 'Modern western outfits and dresses',
        'slug': 'western-dresses'
    },
    {
        'name': 'Lehengas',
        'description': 'Elegant lehengas for festive occasions',
        'slug': 'lehengas'
    },
    {
        'name': 'Accessories',
        'description': 'Jewelry, bags, and fashion accessories',
        'slug': 'accessories'
    },
    {
        'name': 'Ethnic Wear',
        'description': 'Traditional ethnic and fusion wear',
        'slug': 'ethnic-wear'
    }
]

categories = {}
for cat_data in categories_data:
    cat = Category.objects.create(**cat_data)
    categories[cat.slug] = cat
    print(f"  ✓ {cat.name}")

# Sample Products
print("\nAdding sample products...")

products_data = [
    # Sarees
    {
        'category': 'sarees',
        'name': 'Silk Saree with Embroidery',
        'slug': 'silk-saree-embroidery',
        'description': 'Beautiful silk saree with traditional gold embroidery and zari work',
        'price': 4500,
        'discount_price': 3600,
        'available_sizes': 'Free',
        'stock_quantity': 15,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'sarees',
        'name': 'Cotton Saree - Classic Red',
        'slug': 'cotton-saree-classic-red',
        'description': 'Classic red cotton saree perfect for daily wear and casual occasions',
        'price': 1200,
        'discount_price': 950,
        'available_sizes': 'Free',
        'stock_quantity': 25,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'sarees',
        'name': 'Banarasi Silk Saree',
        'slug': 'banarasi-silk-saree',
        'description': 'Traditional Banarasi silk saree with intricate brocade patterns',
        'price': 6500,
        'discount_price': 5200,
        'available_sizes': 'Free',
        'stock_quantity': 8,
        'is_new': True,
        'is_on_sale': False
    },
    {
        'category': 'sarees',
        'name': 'Designer Printed Saree',
        'slug': 'designer-printed-saree',
        'description': 'Contemporary printed saree with modern design patterns',
        'price': 2800,
        'discount_price': 2100,
        'available_sizes': 'Free',
        'stock_quantity': 20,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'sarees',
        'name': 'Chiffon Saree - Elegant Navy',
        'slug': 'chiffon-saree-navy',
        'description': 'Light and elegant chiffon saree perfect for evening events',
        'price': 2200,
        'discount_price': 1650,
        'available_sizes': 'Free',
        'stock_quantity': 18,
        'is_new': False,
        'is_on_sale': True
    },

    # Kurtis
    {
        'category': 'kurtis',
        'name': 'Embroidered Kurti - Purple',
        'slug': 'embroidered-kurti-purple',
        'description': 'Beautiful embroidered kurti with mirror work and traditional design',
        'price': 1800,
        'discount_price': 1350,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 30,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'kurtis',
        'name': 'Cotton Printed Kurti',
        'slug': 'cotton-printed-kurti',
        'description': 'Comfortable cotton kurti with vibrant floral prints',
        'price': 899,
        'discount_price': 649,
        'available_sizes': 'S,M,L,XL,XXL',
        'stock_quantity': 45,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'kurtis',
        'name': 'Silk Blend Kurti - Green',
        'slug': 'silk-blend-kurti-green',
        'description': 'Premium silk blend kurti with subtle embroidery details',
        'price': 2500,
        'discount_price': 1875,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 22,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'kurtis',
        'name': 'Rayon Kurti - Ethnic Design',
        'slug': 'rayon-kurti-ethnic',
        'description': 'Elegant rayon kurti with traditional ethnic patterns',
        'price': 1599,
        'discount_price': 1199,
        'available_sizes': 'S,M,L,XL',
        'stock_quantity': 35,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'kurtis',
        'name': 'Linen Kurti - Summer Collection',
        'slug': 'linen-kurti-summer',
        'description': 'Breathable linen kurti perfect for summer season',
        'price': 1299,
        'discount_price': 999,
        'available_sizes': 'M,L,XL,XXL',
        'stock_quantity': 40,
        'is_new': False,
        'is_on_sale': True
    },

    # Western Dresses
    {
        'category': 'western-dresses',
        'name': 'Black Cocktail Dress',
        'slug': 'black-cocktail-dress',
        'description': 'Elegant black cocktail dress perfect for evening events',
        'price': 3500,
        'discount_price': 2625,
        'available_sizes': 'XS,S,M,L,XL',
        'stock_quantity': 12,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'western-dresses',
        'name': 'Floral Summer Dress',
        'slug': 'floral-summer-dress',
        'description': 'Colorful floral printed dress for casual outings',
        'price': 1999,
        'discount_price': 1499,
        'available_sizes': 'XS,S,M,L,XL',
        'stock_quantity': 28,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'western-dresses',
        'name': 'Maroon Maxi Dress',
        'slug': 'maroon-maxi-dress',
        'description': 'Long elegant maroon maxi dress with a modern silhouette',
        'price': 2800,
        'discount_price': 2100,
        'available_sizes': 'XS,S,M,L,XL,XXL',
        'stock_quantity': 15,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'western-dresses',
        'name': 'Ocean Blue Party Dress',
        'slug': 'ocean-blue-party-dress',
        'description': 'Sophisticated ocean blue party dress with shimmering details',
        'price': 4200,
        'discount_price': 3150,
        'available_sizes': 'XS,S,M,L,XL',
        'stock_quantity': 10,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'western-dresses',
        'name': 'White Linen Dress',
        'slug': 'white-linen-dress',
        'description': 'Classic white linen casual dress perfect for everyday wear',
        'price': 1599,
        'discount_price': 1199,
        'available_sizes': 'S,M,L,XL,XXL',
        'stock_quantity': 32,
        'is_new': False,
        'is_on_sale': True
    },

    # Lehengas
    {
        'category': 'lehengas',
        'name': 'Bridal Lehenga Set',
        'slug': 'bridal-lehenga-set',
        'description': 'Stunning bridal lehenga set with intricate embroidery and zari work',
        'price': 12000,
        'discount_price': 9600,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 5,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'lehengas',
        'name': 'Festival Lehenga - Gold',
        'slug': 'festival-lehenga-gold',
        'description': 'Beautiful gold lehenga set perfect for festivals and celebrations',
        'price': 5500,
        'discount_price': 4125,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 8,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'lehengas',
        'name': 'Contemporary Lehenga - Purple',
        'slug': 'contemporary-lehenga-purple',
        'description': 'Modern contemporary lehenga with traditional touch',
        'price': 3800,
        'discount_price': 2850,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 12,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'lehengas',
        'name': 'Wedding Lehenga Choli',
        'slug': 'wedding-lehenga-choli',
        'description': 'Exquisite wedding lehenga choli with elaborate designs',
        'price': 15000,
        'discount_price': 12000,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 3,
        'is_new': True,
        'is_on_sale': False
    },
    {
        'category': 'lehengas',
        'name': 'Festive Lehenga - Green',
        'slug': 'festive-lehenga-green',
        'description': 'Elegant green lehenga for festive occasions',
        'price': 4500,
        'discount_price': 3375,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 10,
        'is_new': False,
        'is_on_sale': True
    },

    # Accessories
    {
        'category': 'accessories',
        'name': 'Golden Statement Necklace',
        'slug': 'golden-statement-necklace',
        'description': 'Bold golden statement necklace with traditional designs',
        'price': 1500,
        'discount_price': 1125,
        'available_sizes': 'Free',
        'stock_quantity': 20,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'accessories',
        'name': 'Pearl Bangle Set',
        'slug': 'pearl-bangle-set',
        'description': 'Elegant pearl bangle set with traditional patterns',
        'price': 899,
        'discount_price': 649,
        'available_sizes': 'Free',
        'stock_quantity': 30,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'accessories',
        'name': 'Embroidered Clutch Bag',
        'slug': 'embroidered-clutch-bag',
        'description': 'Beautiful embroidered clutch bag for evening events',
        'price': 1999,
        'discount_price': 1499,
        'available_sizes': 'Free',
        'stock_quantity': 15,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'accessories',
        'name': 'Oxidized Silver Earrings',
        'slug': 'oxidized-silver-earrings',
        'description': 'Traditional oxidized silver earrings with gemstones',
        'price': 799,
        'discount_price': 599,
        'available_sizes': 'Free',
        'stock_quantity': 25,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'accessories',
        'name': 'Designer Handbag',
        'slug': 'designer-handbag',
        'description': 'Premium designer handbag with leather finish',
        'price': 3500,
        'discount_price': 2625,
        'available_sizes': 'Free',
        'stock_quantity': 10,
        'is_new': True,
        'is_on_sale': True
    },

    # Ethnic Wear
    {
        'category': 'ethnic-wear',
        'name': 'Anarkali Suit - Pink',
        'slug': 'anarkali-suit-pink',
        'description': 'Beautiful anarkali suit with traditional patterns and embroidery',
        'price': 3200,
        'discount_price': 2400,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 18,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'ethnic-wear',
        'name': 'Salwar Kameez - Blue',
        'slug': 'salwar-kameez-blue',
        'description': 'Traditional salwar kameez set in royal blue with embroidery',
        'price': 2500,
        'discount_price': 1875,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 22,
        'is_new': False,
        'is_on_sale': True
    },
    {
        'category': 'ethnic-wear',
        'name': 'Palazzo Suit Set',
        'slug': 'palazzo-suit-set',
        'description': 'Modern palazzo suit set with contemporary ethnic designs',
        'price': 2800,
        'discount_price': 2100,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 20,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'ethnic-wear',
        'name': 'Sharara Suit - Red',
        'slug': 'sharara-suit-red',
        'description': 'Graceful sharara suit with intricate embroidery work',
        'price': 4500,
        'discount_price': 3375,
        'available_sizes': 'M,L,XL',
        'stock_quantity': 12,
        'is_new': True,
        'is_on_sale': True
    },
    {
        'category': 'ethnic-wear',
        'name': 'Fusion Ethnic Wear',
        'slug': 'fusion-ethnic-wear',
        'description': 'Trendy fusion wear combining ethnic and modern styles',
        'price': 2200,
        'discount_price': 1650,
        'available_sizes': 'S,M,L,XL',
        'stock_quantity': 25,
        'is_new': False,
        'is_on_sale': True
    },
]

# Add products to different categories
# First, create a placeholder image if needed
from PIL import Image as PILImage
from io import BytesIO
from django.core.files.base import ContentFile

def create_placeholder_image(name, product_name, category):
    """Create realistic designer clothing product images"""
    from PIL import ImageDraw, ImageFont, ImageFilter
    import random
    
    img = PILImage.new('RGB', (400, 500), color='#F5F5F5')
    draw = ImageDraw.Draw(img, 'RGBA')
    font = ImageFont.load_default()
    
    # Different designs for each category
    if category == 'sarees':
        # Realistic saree with drapes
        colors = ['#8B0000', '#B22222', '#DC143C', '#FF6347', '#CD5C5C', '#A52A2A', '#800020']
        accent_colors = ['#FFD700', '#DEB887', '#F4A460', '#DAA520', '#B8860B']
        base_color = random.choice(colors)
        accent = random.choice(accent_colors)
        
        # Saree body
        draw.rectangle([0, 80, 280, 450], fill=base_color)
        
        # Saree pallu (end piece)
        draw.polygon([(280, 80), (400, 0), (400, 350), (280, 450)], fill=accent)
        
        # Realistic fabric texture with lines
        for i in range(10, 280, 12):
            draw.line([(i, 80), (i, 450)], fill='rgba(255,255,255,20)', width=1)
        
        # Pallu embroidery patterns
        for x in range(300, 400, 40):
            for y in range(50, 400, 50):
                draw.ellipse([x-8, y-8, x+8, y+8], fill='rgba(255,255,255,100)', outline='rgba(255,255,255,50)')
        
        # Border design
        draw.rectangle([280, 80, 400, 100], fill=accent, outline='white', width=2)
        draw.rectangle([280, 430, 400, 450], fill=accent, outline='white', width=2)
    
    elif category == 'kurtis':
        # Realistic kurti/tunic design
        colors = ['#FF8C69', '#FF7F50', '#FF6347', '#FF8C00', '#FF69B4', '#DDA0DD', '#BA55D3']
        base_color = random.choice(colors)
        
        # Kurti body (A-line shape)
        draw.polygon([(100, 80), (300, 80), (350, 450), (50, 450)], fill=base_color)
        
        # Neckline
        draw.ellipse([150, 75, 250, 120], fill='white', outline=base_color, width=2)
        
        # Embroidery on front
        draw.rectangle([140, 150, 260, 200], fill='rgba(255,255,255,50)', outline='#FFD700', width=2)
        
        # Vertical embroidery pattern
        for y in range(100, 400, 50):
            draw.line([(200, y), (200, y+30)], fill='#FFD700', width=3)
        
        # Sleeve details
        draw.polygon([(80, 100), (100, 100), (130, 200), (110, 200)], fill=base_color)
        draw.polygon([(320, 100), (300, 100), (270, 200), (290, 200)], fill=base_color)
        
        # Fabric lines for texture
        for i in range(0, 400, 25):
            draw.line([(i, 100), (i+150, 450)], fill='rgba(255,255,255,15)', width=1)
    
    elif category == 'western-dresses':
        # Modern dress design
        colors = ['#228B22', '#2F4F4F', '#191970', '#4B0082', '#8B008B', '#8B4513']
        base_color = random.choice(colors)
        
        # Dress body
        draw.polygon([(120, 60), (280, 60), (320, 450), (80, 450)], fill=base_color)
        
        # Collar/neckline detail
        draw.polygon([(150, 55), (250, 55), (260, 100), (140, 100)], fill='white', outline=base_color, width=2)
        
        # Waist definition line
        draw.line([(100, 200), (300, 200)], fill='rgba(255,255,255,100)', width=2)
        
        # Buttons down the middle
        for y in range(100, 400, 50):
            draw.ellipse([190, y, 210, y+20], fill='rgba(0,0,0,80)', outline='rgba(0,0,0,50)', width=2)
        
        # Fabric subtle pattern
        for i in range(100, 300, 20):
            draw.line([(i, 60), (i, 450)], fill='rgba(255,255,255,10)', width=1)
    
    elif category == 'lehengas':
        # Traditional lehenga with detailed design
        colors = ['#FF6347', '#DC143C', '#8B0000', '#B22222', '#FF8C00', '#FFD700']
        top_color = random.choice(colors)
        accent = random.choice(['#FFD700', '#FFA500', '#FF69B4'])
        
        # Choli (top)
        draw.rectangle([120, 80, 280, 180], fill=top_color)
        draw.polygon([(110, 180), (290, 180), (320, 220), (80, 220)], fill=top_color)
        
        # Lehenga skirt (flared)
        draw.polygon([(80, 220), (320, 220), (360, 450), (40, 450)], fill=accent)
        
        # Skirt pleats
        for i in range(80, 360, 30):
            draw.line([(i, 220), (i-40, 450)], fill='rgba(0,0,0,30)', width=2)
        
        # Embroidery on choli
        for x in range(140, 280, 30):
            draw.polygon([(x, 130), (x+10, 150), (x, 170)], fill='#FFD700')
        
        # Lehenga border design
        draw.rectangle([40, 430, 360, 450], fill='#FFD700', outline='white', width=2)
        
        # Decorative patterns on skirt
        for i in range(100, 340, 60):
            draw.ellipse([i-15, 280, i+15, 320], fill='rgba(255,255,255,50)', outline='#FFD700', width=1)
    
    elif category == 'accessories':
        # Jewelry/accessories showcase
        bg_colors = ['#FFE4E1', '#FFF8DC', '#F0E68C', '#E6E6FA', '#F5F5DC']
        bg_color = random.choice(bg_colors)
        draw.rectangle([0, 0, 399, 499], fill=bg_color)
        
        # Necklace
        draw.ellipse([80, 100, 320, 280], fill='rgba(184, 134, 11, 50)', outline='#B8860B', width=3)
        
        # Jewels/gems on necklace
        for i in range(100, 320, 30):
            draw.ellipse([i-10, 180-20, i+10, 180+20], fill='#FFD700', outline='#DAA520', width=2)
        
        # Center pendant
        draw.polygon([(200, 260), (210, 290), (200, 310), (190, 290)], fill='#FF69B4', outline='#FFD700', width=2)
        
        # Add earrings
        draw.ellipse([100, 120, 130, 150], fill='#C0C0C0', outline='#808080', width=2)
        draw.ellipse([270, 120, 300, 150], fill='#C0C0C0', outline='#808080', width=2)
        
        # Add bangles on sides
        draw.ellipse([50, 200, 100, 280], fill='rgba(255, 215, 0, 30)', outline='#FFD700', width=2)
        draw.ellipse([300, 200, 350, 280], fill='rgba(255, 215, 0, 30)', outline='#FFD700', width=2)
    
    elif category == 'ethnic-wear':
        # Salwar kameez or suit
        colors = ['#8B4513', '#FF4500', '#FF6347', '#DC143C', '#1E90FF', '#4169E1']
        base_color = random.choice(colors)
        
        # Kameez (top tunic)
        draw.polygon([(100, 60), (300, 60), (330, 250), (70, 250)], fill=base_color)
        
        # Neckline
        draw.ellipse([(150, 55), (250, 105)], fill='white', outline=base_color, width=2)
        
        # Salwar (bottom pants - flared)
        draw.polygon([(90, 250), (310, 250), (350, 450), (50, 450)], fill=base_color)
        
        # Dupatta (scarf)
        draw.polygon([(280, 100), (400, 40), (380, 300), (250, 280)], fill='rgba(255, 182, 193, 100)', outline='#FF69B4', width=2)
        
        # Embroidery borders
        draw.rectangle([70, 240, 330, 260], fill='#FFD700', outline='white', width=2)
        draw.rectangle([50, 440, 350, 450], fill='#FFD700', outline='white', width=2)
        
        # Decorative patterns on kameez
        for x in range(130, 270, 40):
            for y in range(80, 240, 50):
                draw.polygon([(x, y), (x+15, y), (x+7, y+15)], fill='#FFD700')
    
    # Product name overlay
    product_display = product_name if len(product_name) <= 28 else product_name[:25] + '...'
    
    # Semi-transparent dark background for text readability
    draw.rectangle([0, 420, 400, 500], fill='rgba(0,0,0,130)')
    draw.text((10, 435), product_display, fill='white', font=font)
    draw.text((10, 460), category.upper(), fill='rgba(255,255,255,200)', font=font)
    
    img_io = BytesIO()
    img.save(img_io, 'JPEG', quality=90)
    img_io.seek(0)
    return ContentFile(img_io.read(), name=f'{name}.jpg')

products_by_category = {
    'sarees': products_data[0:5],
    'kurtis': products_data[5:10],
    'western-dresses': products_data[10:15],
    'lehengas': products_data[15:20],
    'accessories': products_data[20:25],
    'ethnic-wear': products_data[25:30],
}

product_count = 0
for cat_slug, prods in products_by_category.items():
    for prod_data in prods:
        category = categories[prod_data.pop('category')]
        product = Product(category=category, **prod_data)
        product.image = create_placeholder_image(prod_data['slug'], prod_data['name'], cat_slug)
        product.save()
        product_count += 1
        print(f"  ✓ {product.name} - ₹{product.price}")

print(f"\n✅ Successfully added {product_count} products!")
print(f"✅ {len(categories)} categories created!")
print("\n🎉 Admin login:")
print("   URL: http://localhost:8000/admin")
print("   Username: admin")
print("   Password: admin123")
