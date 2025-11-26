from django.core.management.base import BaseCommand
from products.models import Category, Product


class Command(BaseCommand):
    help = 'Populate database with sample products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating categories...')
        
        # Create categories
        electronics = Category.objects.create(
            name='Electronics',
            slug='electronics',
            description='Latest gadgets and electronic devices'
        )
        
        clothing = Category.objects.create(
            name='Clothing',
            slug='clothing',
            description='Fashionable apparel for all occasions'
        )
        
        books = Category.objects.create(
            name='Books',
            slug='books',
            description='Bestselling books and literature'
        )
        
        home = Category.objects.create(
            name='Home & Garden',
            slug='home-garden',
            description='Everything for your home and garden'
        )
        
        sports = Category.objects.create(
            name='Sports',
            slug='sports',
            description='Sports equipment and fitness gear'
        )
        
        self.stdout.write('Creating products...')
        
        # Electronics
        Product.objects.create(
            category=electronics,
            name='Wireless Headphones Pro',
            slug='wireless-headphones-pro',
            description='Premium noise-cancelling wireless headphones with 30-hour battery life. Crystal clear sound quality with deep bass and comfortable ear cushions.',
            price=199.99,
            stock=50,
            available=True
        )
        
        Product.objects.create(
            category=electronics,
            name='Smart Watch Ultra',
            slug='smart-watch-ultra',
            description='Advanced smartwatch with fitness tracking, heart rate monitor, GPS, and water resistance. Compatible with iOS and Android.',
            price=349.99,
            stock=30,
            available=True
        )
        
        Product.objects.create(
            category=electronics,
            name='4K Webcam',
            slug='4k-webcam',
            description='Professional 4K webcam with auto-focus and built-in microphone. Perfect for streaming and video calls.',
            price=129.99,
            stock=25,
            available=True
        )
        
        Product.objects.create(
            category=electronics,
            name='Portable Bluetooth Speaker',
            slug='portable-bluetooth-speaker',
            description='Waterproof portable speaker with 360-degree sound and 12-hour battery life. Perfect for outdoor adventures.',
            price=79.99,
            stock=100,
            available=True
        )
        
        # Clothing
        Product.objects.create(
            category=clothing,
            name='Premium Cotton T-Shirt',
            slug='premium-cotton-tshirt',
            description='Soft, breathable 100% organic cotton t-shirt. Available in multiple colors. Perfect for everyday wear.',
            price=29.99,
            stock=200,
            available=True
        )
        
        Product.objects.create(
            category=clothing,
            name='Designer Denim Jeans',
            slug='designer-denim-jeans',
            description='Classic fit denim jeans with premium stitching and comfortable stretch fabric. Timeless style.',
            price=89.99,
            stock=75,
            available=True
        )
        
        Product.objects.create(
            category=clothing,
            name='Winter Jacket',
            slug='winter-jacket',
            description='Warm, insulated winter jacket with water-resistant outer shell. Multiple pockets and adjustable hood.',
            price=149.99,
            stock=40,
            available=True
        )
        
        # Books
        Product.objects.create(
            category=books,
            name='The Art of Programming',
            slug='art-of-programming',
            description='Comprehensive guide to modern programming practices. Perfect for beginners and experienced developers.',
            price=49.99,
            stock=60,
            available=True
        )
        
        Product.objects.create(
            category=books,
            name='Mystery Novel Collection',
            slug='mystery-novel-collection',
            description='Bestselling mystery novels bundle. Three thrilling stories that will keep you on the edge of your seat.',
            price=34.99,
            stock=45,
            available=True
        )
        
        Product.objects.create(
            category=books,
            name='Cooking Masterclass',
            slug='cooking-masterclass',
            description='Learn to cook like a professional chef with this comprehensive cookbook featuring 200+ recipes.',
            price=39.99,
            stock=55,
            available=True
        )
        
        # Home & Garden
        Product.objects.create(
            category=home,
            name='Smart LED Bulbs (4-Pack)',
            slug='smart-led-bulbs',
            description='WiFi-enabled color-changing LED bulbs. Control with your smartphone or voice assistant.',
            price=59.99,
            stock=80,
            available=True
        )
        
        Product.objects.create(
            category=home,
            name='Luxury Bed Sheets Set',
            slug='luxury-bed-sheets',
            description='Premium Egyptian cotton bed sheets. Silky smooth, breathable, and durable. Queen size.',
            price=119.99,
            stock=35,
            available=True
        )
        
        Product.objects.create(
            category=home,
            name='Indoor Plant Collection',
            slug='indoor-plant-collection',
            description='Set of 5 easy-care indoor plants perfect for home or office. Includes care instructions.',
            price=69.99,
            stock=20,
            available=True
        )
        
        # Sports
        Product.objects.create(
            category=sports,
            name='Yoga Mat Premium',
            slug='yoga-mat-premium',
            description='Extra thick, non-slip yoga mat with carrying strap. Perfect for yoga, pilates, and stretching.',
            price=44.99,
            stock=90,
            available=True
        )
        
        Product.objects.create(
            category=sports,
            name='Adjustable Dumbbells Set',
            slug='adjustable-dumbbells',
            description='Space-saving adjustable dumbbells from 5-52.5 lbs. Perfect for home workouts.',
            price=299.99,
            stock=15,
            available=True
        )
        
        Product.objects.create(
            category=sports,
            name='Running Shoes Pro',
            slug='running-shoes-pro',
            description='Lightweight running shoes with advanced cushioning and breathable mesh. Perfect for long-distance running.',
            price=129.99,
            stock=65,
            available=True
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully created sample data!'))
        self.stdout.write(f'Created {Category.objects.count()} categories')
        self.stdout.write(f'Created {Product.objects.count()} products')
