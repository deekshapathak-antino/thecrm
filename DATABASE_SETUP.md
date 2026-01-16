# Database Setup Guide - CRM HRMS Portal

## 📊 How Database Works in This Application

### Data Flow: UI → Backend → Database

1. **User fills form in UI** (e.g., Add Employee form)
2. **JavaScript sends data** via API call to Django backend
3. **Django views receive data** and validate it
4. **Django ORM saves to database** using `Employee.objects.create()` or `Attendance.objects.update_or_create()`
5. **Data is stored permanently** in the database tables

### Database Tables

The application has 2 main tables:

1. **employees_employee** - Stores all employee records
   - id (Primary Key)
   - employee_id (Unique)
   - full_name
   - email
   - department
   - created_at
   - updated_at

2. **employees_attendance** - Stores all attendance records
   - id (Primary Key)
   - employee_id (Foreign Key → employees_employee)
   - date
   - status (Present/Absent)
   - created_at

## 🔧 Database Setup Options

### Option 1: SQLite (Current - Development)

**Already configured!** No setup needed. Data is stored in `db.sqlite3` file.

**Pros:**
- No installation required
- Perfect for development
- All data in one file

**Cons:**
- Not suitable for production
- Limited concurrent access
- No advanced features

**To use SQLite:**
```bash
# Already working! Just run:
python manage.py migrate
python manage.py runserver
```

### Option 2: PostgreSQL (Recommended for Production)

PostgreSQL is a powerful, production-ready database.

#### Step 1: Install PostgreSQL

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Windows:**
Download from https://www.postgresql.org/download/windows/

#### Step 2: Create Database and User

```bash
# Switch to postgres user
sudo -u postgres psql

# In PostgreSQL prompt, run:
CREATE DATABASE crm_db;
CREATE USER crm_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE crm_db TO crm_user;
ALTER USER crm_user CREATEDB;
\q
```

#### Step 3: Install Python Dependencies

```bash
source venv_new/bin/activate
pip install psycopg2-binary dj-database-url
```

#### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add:
```env
DATABASE_URL=postgresql://crm_user:your_secure_password@localhost:5432/crm_db
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

#### Step 5: Run Migrations

```bash
python manage.py migrate
```

#### Step 6: Test Database Connection

```bash
python manage.py dbshell
# You should see PostgreSQL prompt
# Type \dt to see tables
# Type \q to exit
```

### Option 3: Cloud Database (Render/Railway)

When deploying to Render or Railway, they provide PostgreSQL automatically:

1. **Render:**
   - Add PostgreSQL service in dashboard
   - Copy the Internal Database URL
   - Add as `DATABASE_URL` environment variable

2. **Railway:**
   - Add PostgreSQL plugin
   - `DATABASE_URL` is automatically set

## 🔍 Verify Data is Being Saved

### Method 1: Django Admin Panel

1. Create superuser:
```bash
python manage.py createsuperuser
```

2. Run server and visit: `http://localhost:8000/admin`
3. Login and see all employees and attendance records

### Method 2: Django Shell

```bash
python manage.py shell
```

```python
from employees.models import Employee, Attendance

# View all employees
employees = Employee.objects.all()
for emp in employees:
    print(f"{emp.employee_id} - {emp.full_name} - {emp.email}")

# View all attendance records
attendances = Attendance.objects.all()
for att in attendances:
    print(f"{att.employee.full_name} - {att.date} - {att.status}")

# Count records
print(f"Total Employees: {Employee.objects.count()}")
print(f"Total Attendance Records: {Attendance.objects.count()}")
```

### Method 3: Direct Database Query

**For SQLite:**
```bash
sqlite3 db.sqlite3
.tables
SELECT * FROM employees_employee;
SELECT * FROM employees_attendance;
```

**For PostgreSQL:**
```bash
psql -U crm_user -d crm_db
\dt
SELECT * FROM employees_employee;
SELECT * FROM employees_attendance;
```

## 📝 How Data Persists

### When You Add an Employee:

1. User fills form → JavaScript sends POST to `/api/employees/create/`
2. `api_employee_create()` view receives data
3. `Employee.objects.create()` saves to database
4. Data is **permanently stored** in `employees_employee` table
5. Page refreshes and shows new employee from database

### When You Mark Attendance:

1. User fills attendance form → JavaScript sends POST to `/api/attendance/create/`
2. `api_attendance_create()` view receives data
3. `Attendance.objects.update_or_create()` saves to database
4. Data is **permanently stored** in `employees_attendance` table
5. Dashboard updates showing new attendance record

## 🔄 Migrating from SQLite to PostgreSQL

If you want to move existing data:

```bash
# 1. Export data from SQLite
python manage.py dumpdata employees > data.json

# 2. Switch to PostgreSQL (update .env with DATABASE_URL)
# 3. Run migrations on PostgreSQL
python manage.py migrate

# 4. Load data into PostgreSQL
python manage.py loaddata data.json
```

## 🛠️ Troubleshooting

### Database Connection Error

```bash
# Check if PostgreSQL is running
sudo systemctl status postgresql

# Check connection
psql -U crm_user -d crm_db -h localhost
```

### Migration Issues

```bash
# Reset migrations (CAUTION: Deletes data)
python manage.py migrate employees zero
python manage.py migrate employees

# Or create fresh migrations
python manage.py makemigrations
python manage.py migrate
```

## ✅ Current Status

Your application is **already saving all data to the database!**

- ✅ Employee records → Saved to `employees_employee` table
- ✅ Attendance records → Saved to `employees_attendance` table
- ✅ All UI entries are persisted in database
- ✅ Data survives server restarts

The database is working correctly with SQLite. For production, switch to PostgreSQL using the steps above.
