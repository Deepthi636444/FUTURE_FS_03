import os
import django
from io import BytesIO
from django.core.files.base import ContentFile
from PIL import Image as PILImage
import urllib.request

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elegant_trends.settings')
django.setup()

from boutique.models import Product

# Bing image URLs for Anarkali suits
anarkali_image_urls = [
    "https://www.bing.com/th?id=OPAC.lZTazBcnEkcTgA474C474&o=5&pid=21.1&w=140&h=140&rs=1&qlt=100&dpr=1.3&o=2&c=8&pcl=f5f5f5",
    "https://www.bing.com/th?id=OPAC.h5U9sDgV9tsX%2fA474C474&o=5&pid=21.1&w=140&h=140&rs=1&qlt=100&dpr=1.3&o=2&c=8&pcl=f5f5f5",
    "https://www.bing.com/th?id=OPAC.JMqxnyA0Rq0%2fgA474C474&o=5&pid=21.1&w=140&h=140&rs=1&qlt=100&dpr=1.3&o=2&c=8&pcl=f5f5f5",
    "https://www.bing.com/th?id=OPAC.lUdrVJDYp7LtkA474C474&o=5&pid=21.1&w=140&h=140&rs=1&qlt=100&dpr=1.3&o=2&c=8&pcl=f5f5f5"
]

def download_image(url, product_slug):
    """Download image from URL with proper headers"""
    try:
        print(f"  Downloading from Bing...", end=" ")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://www.bing.com/'
        }
        
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as response:
            img_data = response.read()
            img = PILImage.open(BytesIO(img_data))
            
            # Resize to standard dimensions
            img.thumbnail((400, 500), PILImage.Resampling.LANCZOS)
            
            # Convert to JPEG
            img_io = BytesIO()
            img.convert('RGB').save(img_io, 'JPEG', quality=85)
            img_io.seek(0)
            
            print("SUCCESS!")
            return ContentFile(img_io.read(), name=f'{product_slug}.jpg')
    except Exception as e:
        print(f"Failed - {str(e)[:40]}")
        return None

print("Updating Anarkali Suit - Pink with real images...\n")

# Update Anarkali product
try:
    product = Product.objects.get(slug='anarkali-suit-pink')
    print(f"Found product: {product.name}\n")
    
    # Try each image URL
    for idx, url in enumerate(anarkali_image_urls, 1):
        print(f"Trying URL {idx}/4:")
        img_file = download_image(url, product.slug)
        
        if img_file:
            product.image = img_file
            product.save()
            print(f"  UPDATED: Anarkali Suit - Pink with real image!\n")
            break
    
except Product.DoesNotExist:
    print("ERROR: Product not found")
except Exception as e:
    print(f"ERROR: {e}")

print("Refresh your browser to see the updated image!")
