# 🌈 KinderCare Management System

A beautiful web-based information system for kindergarten management built with Django REST Framework + MySQL + Vanilla JS.

---

## 📁 Project Structure

```
kindergarten/
├── manage.py
├── requirements.txt
├── .env                        ← Your environment config
├── kindergarten/               ← Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                       ← Main DRF app
│   ├── models.py               ← All database models
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── management/commands/
│       └── seed_data.py        ← Sample data seeder
└── templates/
    ├── base.html               ← Sidebar + layout
    ├── index.html              ← Dashboard
    ├── children.html
    ├── groups.html
    ├── staff.html
    ├── attendance.html
    ├── announcements.html
    ├── menu.html
    └── static/
        ├── css/style.css
        └── js/app.js
```

---

## ⚙️ Setup Instructions

### 1. Create MySQL Database

```sql
CREATE DATABASE kindergarten_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Configure Environment

Edit `.env` file:
```
SECRET_KEY=your-very-secret-key-here
DEBUG=True
DB_NAME=kindergarten_db
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User

```bash
python manage.py createsuperuser
```

### 6. Load Sample Data (Optional)

```bash
python manage.py seed_data
```

### 7. Run the Server

```bash
python manage.py runserver
```

Open: **http://127.0.0.1:8000**

---

## 🌐 Pages

| URL | Page |
|-----|------|
| `/` | Dashboard with stats |
| `/children/` | Children registry |
| `/groups/` | Group management |
| `/staff/` | Staff directory |
| `/attendance/` | Daily attendance |
| `/announcements/` | Announcements board |
| `/menu/` | Weekly food menu |
| `/admin/` | Django admin panel |

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/dashboard/` | Stats summary |
| GET/POST | `/api/groups/` | Groups list |
| GET/PUT/DELETE | `/api/groups/<id>/` | Group detail |
| GET/POST | `/api/staff/` | Staff list |
| GET/PUT/DELETE | `/api/staff/<id>/` | Staff detail |
| GET/POST | `/api/children/` | Children list |
| GET/PUT/DELETE | `/api/children/<id>/` | Child detail |
| GET/POST | `/api/attendance/` | Attendance (supports bulk POST) |
| PUT/DELETE | `/api/attendance/<id>/` | Attendance detail |
| GET/POST | `/api/announcements/` | Announcements |
| PUT/DELETE | `/api/announcements/<id>/` | Announcement detail |
| GET/POST | `/api/menu/` | Weekly menu |
| PUT/DELETE | `/api/menu/<id>/` | Menu detail |

---

## 🎨 Tech Stack

- **Backend**: Django 4.2 + Django REST Framework
- **Database**: MySQL (via mysqlclient)
- **Frontend**: Vanilla JS (Fetch API) + Custom CSS
- **Fonts**: Baloo 2 + Nunito (Google Fonts)
- **No external JS frameworks** — pure HTML/CSS/JS
