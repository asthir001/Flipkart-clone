# Flipkart Clone

A comprehensive e-commerce web application built with Django Framework that replicates core Flipkart functionality with pure CSS styling.

## 🚀 Features

### User Management
- User registration and authentication
- User profile management
- Custom signup forms with validation

### Product Management
- Product catalog with detailed information
- Category-based product filtering (Electronics, Clothing, Medical, Accessories, Furniture, Home Essentials)
- Product search and exploration
- Detailed product views with ratings and descriptions
- Country of origin tracking

### Shopping Experience
- Shopping cart functionality
- Add to cart feature
- Product quantity management
- Price tracking and calculations

### Feedback System
- Customer feedback collection
- Rating system (1-5 stars)
- Contact information management

## 🛠️ Technology Stack

- **Backend**: Django 2.2.8
- **Database**: SQLite3
- **Frontend**: HTML, CSS (Bootstrap), JavaScript (jQuery)
- **Styling**: Pure CSS with Bootstrap framework

## 📁 Project Structure

```
flipkart-clone/
├── flipkart/                 # Main Django app
│   ├── models.py            # Database models (Cart, Feedback, ProductInformation)
│   ├── views.py             # View functions for handling requests
│   ├── forms.py             # Django forms (FeedbackForm, SignUpForm)
│   ├── admin.py             # Admin interface configuration
│   ├── migrations/          # Database migrations
│   └── templates/           # HTML templates
├── WebApp/                  # Django project configuration
│   ├── settings.py          # Project settings
│   ├── urls.py              # URL routing
│   └── wsgi.py              # WSGI configuration
├── static/                  # Static files
│   ├── css/                 # CSS files (Bootstrap)
│   ├── js/                  # JavaScript files (jQuery)
│   ├── images/              # Image assets
│   └── admin/               # Django admin static files
├── db.sqlite3               # SQLite database
└── manage.py                # Django management script
```

## 🗃️ Database Models

### ProductInformation
- Product name, price, and description
- Category classification
- Quantity tracking
- Seller information
- Rating system (1-5)
- Country of origin

### Cart
- User cart management
- Product tracking
- Price calculations
- Timestamp tracking

### Feedback
- Customer feedback collection
- Rating system
- Contact information

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Django 2.2.8
- SQLite3

### Installation

1. Clone the repository:
```bash
git clone https://github.com/asthir001/Flipkart-clone.git
cd Flipkart-clone
```

2. Install dependencies:
```bash
pip install django==2.2.8
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

5. Start the development server:
```bash
python manage.py runserver
```

6. Visit `http://localhost:8000` to access the application

## 🔧 Available Views

- **Home**: Product catalog display
- **Explore**: Detailed product information
- **More Info**: Category-based product filtering
- **Cart**: Shopping cart management
- **Feedback**: Customer feedback submission
- **Profile**: User profile management
- **Signup**: User registration

## 👨‍💼 Admin Interface

Access the Django admin panel at `/admin/` to manage:
- Products and inventory
- User feedback
- Shopping cart data
- User accounts

## 🎨 Styling

The application uses:
- **Bootstrap CSS** for responsive design
- **Custom CSS** for Flipkart-specific styling
- **jQuery** for interactive elements
- **Pure CSS** animations and transitions

## 🔄 Key Features Implementation

### Product Filtering
Products can be filtered by categories including Electronics, Clothing, Medical, Accessories, Furniture, and Home Essentials.

### Shopping Cart
Users can add products to cart with automatic price calculation and quantity management.

### User Authentication
Complete user registration and login system with custom forms and validation.

### Feedback System
Integrated customer feedback system with rating capabilities.

## 📝 License

This project is created for educational purposes as a demonstration of Django web development skills.

## 🤝 Contributing

This is a learning project. Feel free to fork and experiment with additional features!

## 📧 Contact

For any queries regarding this project, please use the feedback form within the application.
