import os
import django
from io import BytesIO
from PIL import Image as PILImage
import urllib.request

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elegant_trends.settings')
django.setup()

# Home page background image URL
background_url = "https://th.bing.com/th/id/OIP.89PLNojLJhrJaqMdpubBhQHaE8?w=246&h=180&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3"

# Download path
static_dir = "boutique/static/images"
os.makedirs(static_dir, exist_ok=True)
bg_path = os.path.join(static_dir, "home-bg.jpg")

def download_background(url, output_path):
    """Download background image from URL"""
    try:
        print("Downloading background image...", end=" ")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Referer': 'https://www.bing.com/'
        }
        
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as response:
            img_data = response.read()
            img = PILImage.open(BytesIO(img_data))
            
            # Convert to RGB if needed
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Resize to a reasonable width while maintaining aspect ratio
            img.thumbnail((1200, 800), PILImage.Resampling.LANCZOS)
            
            # Save
            img.save(output_path, 'JPEG', quality=85)
            print("SUCCESS!")
            return True
    except Exception as e:
        print(f"Failed - {str(e)[:50]}")
        return False

if download_background(background_url, bg_path):
    print(f"Background saved to: {bg_path}")
    print("\nImage path for CSS: /static/images/home-bg.jpg")
else:
    print("Failed to download background image")
