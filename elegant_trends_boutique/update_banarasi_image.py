import os
import django
from io import BytesIO
from django.core.files.base import ContentFile
from PIL import Image as PILImage
import urllib.request

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elegant_trends.settings')
django.setup()

from boutique.models import Product

# Bing image URL for Banarasi Saree
banarasi_image_url = "https://th.bing.com/th/id/OIP.obgrLjDz8h4ZbOA9UdQsxQHaLH?w=186&h=279&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"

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

print("Updating Banarasi Silk Saree with real image...\n")

# Update Banarasi product
try:
    product = Product.objects.get(slug='banarasi-silk-saree')
    print(f"Found product: {product.name}\n")
    
    print("Trying Bing URL:")
    img_file = download_image(banarasi_image_url, product.slug)
    
    if img_file:
        product.image = img_file
        product.save()
        print(f"  UPDATED: Banarasi Silk Saree with real image!\n")
    else:
        print("Failed to download image")
    
except Product.DoesNotExist:
    print("ERROR: Product not found")
except Exception as e:
    print(f"ERROR: {e}")

print("Refresh your browser to see the updated image!")
