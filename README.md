# Blog Management System

A full-stack blog management system built with Django 5+ featuring a modern public-facing website and a secure admin dashboard.

---

## 📋 Project Description

Blog Management System (BlogMS) is a production-ready web application for managing blog content. It features a beautiful public website for readers and a comprehensive admin dashboard for content managers. Built with Django, Bootstrap 5, and CKEditor, it provides a seamless experience for creating, managing, and publishing articles.

---

## ✨ Features

### Public Area
- **Landing Page** – Hero section, featured articles, category browser, CTA
- **About Page** – Mission, features, tech stack
- **Contact Page** – Contact information and form
- **Article List** – Search, category filter, pagination (6 per page)
- **Article Detail** – Full content with featured image, related articles

### Admin Dashboard
- **Authentication** – Login/Logout with Django Auth
- **Dashboard Home** – Stats cards (total articles, categories, latest articles, recently updated)
- **Article CRUD** – Create, Read, Update, Delete with rich text editor
- **Category CRUD** – Create, Read, Update, Delete
- **Image Upload** – Featured image for articles
- **Automatic Slug** – Generated from title with uniqueness
- **Dark Mode** – Toggle with localStorage persistence
- **Responsive Sidebar** – Collapsible navigation

### Additional Features
- **CKEditor** – Rich text editing (bold, italic, lists, links, images)
- **Search** – Search by title and content (`?q=keyword`)
- **Pagination** – 6 articles per page with navigation
- **CSRF Protection** – All forms protected
- **Login Required** – Dashboard protected via LoginRequiredMixin

---

## 🛠️ Technology Stack

| Technology       | Purpose              |
|------------------|----------------------|
| Python 3.10+     | Programming Language |
| Django 5+        | Web Framework        |
| Bootstrap 5      | CSS Framework        |
| Bootstrap Icons  | Icon Library         |
| django-ckeditor  | Rich Text Editor     |
| Pillow           | Image Processing     |
| SQLite           | Database             |

---

## 📁 Folder Structure

```
project/
│
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
├── .gitignore                   # Git ignore rules
│
├── config/                      # Django project configuration
│   ├── __init__.py
│   ├── settings.py              # Project settings
│   ├── urls.py                  # Root URL configuration
│   ├── wsgi.py                  # WSGI entry point
│   └── asgi.py                  # ASGI entry point
│
├── blog/                        # Main blog application
│   ├── __init__.py
│   ├── apps.py                  # App configuration
│   ├── models.py                # Database models
│   ├── forms.py                 # Form classes
│   ├── views.py                 # Public views
│   ├── views_dashboard.py       # Dashboard views
│   ├── urls.py                  # URL patterns
│   ├── admin.py                 # Admin registration
│   └── management/
│       └── commands/
│           └── seed_data.py     # Data seeding command
│
├── templates/                   # HTML templates
│   ├── base.html                # Public base template
│   ├── components/
│   │   └── pagination.html      # Reusable pagination
│   ├── public/
│   │   ├── landing.html         # Landing page
│   │   ├── about.html           # About page
│   │   ├── contact.html         # Contact page
│   │   ├── article_list.html    # Article listing
│   │   └── article_detail.html  # Article detail
│   └── dashboard/
│       ├── base_dashboard.html  # Dashboard layout
│       ├── login.html           # Login page
│       ├── home.html            # Dashboard home
│       ├── category_list.html   # Category listing
│       ├── category_form.html   # Category form
│       ├── category_confirm_delete.html
│       ├── article_list.html    # Article listing
│       ├── article_form.html    # Article form
│       └── article_confirm_delete.html
│
├── static/                      # Static assets
│   ├── css/
│   │   ├── style.css            # Public styles
│   │   └── dashboard.css        # Dashboard styles
│   └── js/
│       └── dashboard.js         # Dashboard scripts
│
└── media/                       # User uploads (auto-created)
```

---

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd PPL
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create superuser**
```bash
python manage.py createsuperuser
```

6. **Seed sample data**
```bash
python manage.py seed_data
```

7. **Run development server**
```bash
python manage.py runserver
```

8. **Open in browser**
- Public site: http://127.0.0.1:8000/
- Dashboard: http://127.0.0.1:8000/dashboard/
- Admin: http://127.0.0.1:8000/admin/

---

## 📸 Screenshots

### Landing Page
*Public landing page with hero section and featured articles*

### Article List
*Article listing with search and category filter*

### Article Detail
*Full article view with featured image*

### Dashboard Home
*Admin dashboard with statistics cards*

### Dashboard - Dark Mode
*Dashboard with dark mode enabled*

### Article CRUD
*Create/Edit article with CKEditor*

---

## 🗄️ Database Schema

### Category
| Field      | Type         | Description                |
|------------|-------------|---------------------------|
| id         | BigAutoField | Primary key               |
| name       | CharField    | Category name (unique)     |
| slug       | SlugField    | URL-friendly slug (auto)   |
| created_at | DateTimeField| Creation timestamp         |

### Article
| Field      | Type                  | Description              |
|------------|----------------------|--------------------------|
| id         | BigAutoField          | Primary key              |
| title      | CharField             | Article title            |
| slug       | SlugField             | URL-friendly slug (auto) |
| content    | RichTextUploadingField| Rich HTML content        |
| image      | ImageField            | Featured image           |
| category   | ForeignKey            | Related category         |
| created_at | DateTimeField         | Creation timestamp       |
| updated_at | DateTimeField         | Last update timestamp    |

### Entity Relationship
```
Category (1) ──── (N) Article
```

---

## 🔒 Security

- **CSRF Protection** – All forms include `{% csrf_token %}`
- **LoginRequiredMixin** – Dashboard views require authentication
- **Form Validation** – Server-side validation on all forms
- **Authentication** – Django's built-in auth system

---

## 🔮 Future Improvements

- [ ] User registration and profile management
- [ ] Comment system with moderation
- [ ] Tags and multi-category support
- [ ] Social media sharing
- [ ] Newsletter subscription
- [ ] SEO optimization (sitemap, meta tags)
- [ ] API endpoints with Django REST Framework
- [ ] Docker containerization
- [ ] PostgreSQL for production
- [ ] Automated testing suite
- [ ] CI/CD pipeline

---

## 📄 License

This project is for educational purposes.

---

## 👤 Author

Built with ❤️ using Django & Bootstrap 5.
