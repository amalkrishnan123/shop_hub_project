# ShopHub - Django E-Commerce Website

A modern, full-featured e-commerce platform built with Django, featuring a stunning dark-mode UI, shopping cart, order management, and user authentication.

## 🚀 Quick Start

1. **Activate Virtual Environment**
   ```bash
   .\venv\Scripts\activate
   ```

2. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

3. **Visit the Website**
   - Homepage: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## 🔑 Admin Credentials

- **Username**: `admin`
- **Password**: `admin123`

## ✨ Features

- 🛍️ Product Catalog with 16 sample products
- 🔍 Search & Category Filtering
- 🛒 Session-Based Shopping Cart
- 📦 Order Management & Checkout
- 👤 User Authentication (Register/Login)
- 📱 Fully Responsive Design
- 🌙 Modern Dark Mode UI
- ⚡ Real-time Cart Updates

## 📦 Sample Data

The database includes:
- **5 Categories**: Electronics, Clothing, Books, Home & Garden, Sports
- **16 Products**: Various items with prices ranging from $29.99 to $349.99
- **1 Admin User**: admin/admin123

## 🛠️ Tech Stack

- **Backend**: Django 4.2.26
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS Design System
- **Dependencies**: Django, Pillow

## 📁 Project Structure

```
ecommerce_site/
├── ecommerce/          # Main project config
├── products/           # Product catalog app
├── cart/              # Shopping cart app
├── orders/            # Order management app
├── accounts/          # User authentication app
├── templates/         # HTML templates
├── static/           # CSS, JS, images
├── media/            # User uploads
└── db.sqlite3        # Database
```

## 🎨 Design Highlights

- Vibrant purple and pink gradients
- Glassmorphism effects
- Smooth animations and transitions
- Professional typography (Inter font)
- Responsive grid layouts

## 📝 Management Commands

```bash
# Populate sample data
python manage.py populate_data

# Create superuser
python manage.py create_superuser

# Run migrations
python manage.py migrate
```

## 🌟 Next Steps

1. Customize products in admin panel
2. Add product images
3. Configure email settings
4. Integrate payment gateway (Stripe/PayPal)
5. Deploy to production

## 📄 License

This project is created for educational and demonstration purposes.

---

**Built with ❤️ using Django**
