# 🛍️ ShopVibe - Modern E-Commerce Platform

A sleek and modern e-commerce portal built with Django, featuring a beautiful user interface and robust functionality.

## ✨ Features

- **User Authentication & Registration** - Secure login and signup system
- **Product Catalog** - Browse and search through various book categories
- **Shopping Cart** - Add, remove, and manage items in your cart
- **Order Management** - Complete checkout process with order confirmation
- **Admin Panel** - Comprehensive admin interface for product management
- **Responsive Design** - Modern UI that works on all devices
- **Search Functionality** - Find products quickly and easily

## 🚀 Tech Stack

- **Backend**: Django (Python)
- **Database**: SQLite (easily configurable for production)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design principles

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+ 
- Django 3.0+
- Git

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/LovelyBika/ShopVibe.git
   cd ShopVibe
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up the database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser**
   Navigate to `http://localhost:8000` to see your app in action!

## 📱 Screenshots

*Add screenshots of your app here to showcase the beautiful UI*

## 🗄️ Database

This project uses SQLite for development. For production deployment, consider using PostgreSQL or MySQL.

**Note**: Install SQLite Browser for easier database management during development.

## 🔧 Configuration

- Update `settings.py` for production settings
- Configure media files storage
- Set up proper security settings

## 📁 Project Structure

```
ShopVibe/
├── adminlogin/          # Admin authentication system
├── home/                # Main app with core functionality
├── bookshop/            # Django project settings
├── media/               # User uploaded files
├── static/              # CSS, JS, and images
└── templates/           # HTML templates
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**LovelyBika** - [GitHub Profile](https://github.com/LovelyBika)

## 🙏 Acknowledgments

- Django community for the amazing framework
- All contributors who helped make this project better

---

⭐ **Star this repository if you found it helpful!**
