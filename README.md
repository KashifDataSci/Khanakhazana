# Khanakhazana - Pakistani Cuisine Restaurant Website

A Django-based web application for a Pakistani cuisine restaurant featuring online ordering, table reservations, and order tracking.

## Features

- **Home Page** - Welcome section with restaurant branding
- **Menu** - Browse Pakistani cuisine dishes
- **Cart** - Shopping cart functionality
- **Reservation** - Book tables for dining
- **Order Tracking** - Track your order status
- **Contact** - Get in touch with the restaurant

## Tech Stack

- **Backend**: Django 5
- **Frontend**: HTML5, Tailwind CSS
- **Database**: SQLite (development)
- **Static Files**: CSS, JavaScript, Images

## Project Structure

```
Khanakhazana/
├── core/                      # Main Django app
│   ├── migrations/            # Database migrations
│   ├── static/                # Static assets (CSS, JS, images)
│   │   └── core/
│   │       ├── css/           # Stylesheets
│   │       ├── js/            # JavaScript files
│   │       └── images/        # Image assets
│   ├── templates/             # HTML templates
│   │   └── core/              # App-specific templates
│   ├── admin.py               # Django admin configuration
│   ├── apps.py                # App configuration
│   ├── models.py              # Database models
│   ├── urls.py                # URL routing
│   └── views.py               # View functions
├── khanakhazana/              # Django project settings
│   ├── settings.py            # Project configuration
│   ├── urls.py                # Root URL configuration
│   ├── wsgi.py                # WSGI application
│   └── asgi.py                # ASGI application
├── tailwind/                  # Tailwind CSS configuration
│   ├── input.css              # Tailwind input styles
│   └── package.json           # Node dependencies
├── manage.py                  # Django management script
└── db.sqlite3                 # SQLite database
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 14+ (for Tailwind CSS)
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   cd Khanakhazana
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install django
   ```

4. **Install Node.js dependencies (for Tailwind)**
   ```bash
   cd tailwind
   npm install
   ```

5. **Build Tailwind CSS**
   ```bash
   npm run build
   ```

6. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

7. **Create a superuser (optional, for admin access)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

9. **Open your browser**
   Navigate to `http://127.0.0.1:8000`

## Development

### Running Tailwind CSS in Watch Mode

To automatically rebuild CSS when files change:
```bash
cd tailwind
npm run watch
```

### Django Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin`

## URL Routes

| URL | View | Description |
|-----|------|-------------|
| `/` | Home | Home page |
| `/menu/` | Menu | Menu listing |
| `/cart/` | Cart | Shopping cart |
| `/reservation/` | Reservation | Table booking |
| `/order-track/` | Order Track | Order tracking |
| `/contact/` | Contact | Contact page |

## Customization

### Tailwind Configuration

Edit `tailwind/tailwind.config.js` to customize:
- Color palette
- Typography
- Spacing
- Custom utilities

### Templates

Templates are located in `core/templates/core/`:
- `base.html` - Base template with header/footer
- `home.html` - Homepage template
- `menu.html` - Menu listing template
- `cart.html` - Cart template
- `reservation.html` - Reservation form template
- `order_track.html` - Order tracking template
- `contact.html` - Contact form template

## License

This project is for educational/demonstration purposes.

## Author

Created for Khanakhazana - Authentic Pakistani Cuisine
