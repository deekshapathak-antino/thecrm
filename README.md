# HRMS Lite - Full-Stack Coding Assignment

A lightweight Human Resource Management System built with Django, featuring employee management and attendance tracking.

## 🚀 Project Overview

HRMS Lite is a web-based application that allows administrators to manage employee records and track daily attendance. The system provides a clean, professional interface with smooth animations and a modern Material Design UI.

## ✨ Features

### Employee Management
- ✅ Add new employees with Employee ID, Full Name, Email, and Department
- ✅ View list of all employees
- ✅ Delete employees
- ✅ Form validation and error handling

### Attendance Management
- ✅ Mark attendance for employees (Date, Status: Present/Absent)
- ✅ View attendance records for each employee
- ✅ Filter attendance records by date
- ✅ Filter attendance records by employee ID
- ✅ Display total present days per employee

### Dashboard
- ✅ Overview statistics (Total Employees, Total Attendance Records)
- ✅ Recent attendance records
- ✅ Real-time updates

### UI/UX Features
- ✅ Material Design UI components
- ✅ AOS (Animate On Scroll) animations
- ✅ Responsive design (mobile-friendly)
- ✅ Loading states and error handling
- ✅ Smooth transitions and hover effects

## 🛠️ Tech Stack

- **Backend Framework**: Django 4.2.7
- **Frontend**: Django Templates with Material Design
- **UI Library**: Material Design Lite (MDL)
- **Animations**: AOS (Animate On Scroll)
- **Database**: SQLite (Development) / PostgreSQL (Production)
- **API**: Django Views returning JSON responses

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- PostgreSQL (optional, for production)

## 🔧 Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Deekshaaaa
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: For production deployment with PostgreSQL, use `requirements-prod.txt` instead:
```bash
pip install -r requirements-prod.txt
```

### 4. Environment Variables

Create a `.env` file in the root directory (optional for development):

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgresql://user:password@localhost:5432/hrms_lite
```

For development, you can skip this step as the project uses default values.

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Optional - for Django Admin)

```bash
python manage.py createsuperuser
```

### 7. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 8. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## 📁 Project Structure

```
hrms-lite/
├── hrms_lite/          # Main Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── employees/          # Employees app
│   ├── models.py      # Employee and Attendance models
│   ├── views.py       # API views returning JSON
│   ├── urls.py        # URL routing
│   └── admin.py       # Django admin configuration
├── templates/          # HTML templates
│   ├── base.html
│   └── employees/
│       └── index.html
├── static/            # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── requirements.txt
├── manage.py
└── README.md
```

## 🔌 API Endpoints

All endpoints return JSON responses:

### Employees
- `GET /api/employees/` - Get all employees
- `POST /api/employees/create/` - Create new employee
- `DELETE /api/employees/<id>/delete/` - Delete employee

### Attendance
- `GET /api/attendance/` - Get all attendance records
- `GET /api/attendance/?date=YYYY-MM-DD` - Filter by date
- `GET /api/attendance/?employee_id=EMP001` - Filter by employee ID
- `GET /api/attendance/<employee_id>/` - Get attendance for specific employee
- `POST /api/attendance/create/` - Mark attendance

### Dashboard
- `GET /api/dashboard/stats/` - Get dashboard statistics

## 🚢 Deployment

### Deploying to Render/Railway

1. **Create a new Web Service** on Render or Railway
2. **Connect your GitHub repository**
3. **Set Environment Variables**:
   - `SECRET_KEY`: Generate a secure secret key
   - `DEBUG`: Set to `False` for production
   - `ALLOWED_HOSTS`: Your domain (e.g., `your-app.onrender.com`)
   - `DATABASE_URL`: PostgreSQL connection string (provided by Render/Railway)

4. **Build Command**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Start Command**:
   ```bash
   python manage.py migrate && python manage.py collectstatic --noinput && gunicorn hrms_lite.wsgi:application
   ```

6. **Add PostgreSQL Database** (if using Render/Railway):
   - Create a PostgreSQL database
   - The `DATABASE_URL` will be automatically set

### Additional Requirements for Production

Install gunicorn for production:
```bash
pip install gunicorn
```

Add to `requirements.txt`:
```
gunicorn==21.2.0
```

## 🧪 Testing the Application

1. **Add an Employee**:
   - Fill in Employee ID, Full Name, Email, and Department
   - Click "Add Employee"

2. **Mark Attendance**:
   - Enter Employee ID, select Date and Status
   - Click "Mark Attendance"

3. **View Records**:
   - Scroll to see all employees and attendance records
   - Use filters to search by date or employee ID

## 📝 Assumptions & Limitations

### Assumptions
- Single admin user (no authentication required)
- Employee ID is unique
- One attendance record per employee per day (can be updated)
- Date format: YYYY-MM-DD

### Limitations
- No user authentication system
- No leave management features
- No payroll features
- No advanced HR features
- No email notifications

## 🎯 Bonus Features Implemented

- ✅ Filter attendance records by date
- ✅ Display total present days per employee
- ✅ Basic dashboard summary with statistics and recent records

## 📄 License

This project is created for educational/assignment purposes.

## 👤 Author

Created as part of a full-stack coding assignment.

---

**Note**: Make sure to update the `SECRET_KEY` and set `DEBUG=False` before deploying to production!
