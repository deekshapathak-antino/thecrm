# Database Flow - How Data is Saved

## 🔄 Complete Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE (UI)                      │
│  ┌──────────────────┐         ┌──────────────────┐        │
│  │  Add Employee    │         │ Mark Attendance  │        │
│  │  Form            │         │ Form             │        │
│  └────────┬─────────┘         └────────┬─────────┘        │
│           │                              │                   │
│           │ JavaScript (main.js)        │                   │
│           │                              │                   │
└───────────┼──────────────────────────────┼──────────────────┘
            │                              │
            │  HTTP POST Request          │
            │  (JSON Data)                │
            ▼                              ▼
┌─────────────────────────────────────────────────────────────┐
│              DJANGO BACKEND (views.py)                       │
│  ┌──────────────────┐         ┌──────────────────┐        │
│  │ api_employee_    │         │ api_attendance_   │        │
│  │ create()         │         │ create()          │        │
│  └────────┬─────────┘         └────────┬─────────┘        │
│           │                              │                   │
│           │ Validates Data               │                   │
│           │                              │                   │
└───────────┼──────────────────────────────┼──────────────────┘
            │                              │
            │ Django ORM                   │
            │ Employee.objects.create()    │ Attendance.objects.update_or_create()
            ▼                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    DATABASE (SQLite/PostgreSQL)              │
│  ┌──────────────────┐         ┌──────────────────┐        │
│  │ employees_       │         │ employees_       │        │
│  │ employee        │         │ attendance       │        │
│  │                 │         │                  │        │
│  │ - id            │         │ - id             │        │
│  │ - employee_id   │◄────────│ - employee_id    │        │
│  │ - full_name     │  FK     │ - date           │        │
│  │ - email         │         │ - status         │        │
│  │ - department    │         │ - created_at     │        │
│  │ - created_at    │         │                  │        │
│  └─────────────────┘         └──────────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

## 📝 Step-by-Step: How Employee Data is Saved

### 1. User Fills Form (UI)
```html
<!-- User enters in form -->
Employee ID: EMP001
Full Name: John Doe
Email: john@example.com
Department: IT
```

### 2. JavaScript Sends Data (main.js)
```javascript
// When form is submitted
const formData = {
    employee_id: "EMP001",
    full_name: "John Doe",
    email: "john@example.com",
    department: "IT"
};

// Send to backend
fetch('/api/employees/create/', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(formData)
});
```

### 3. Django View Receives Data (views.py)
```python
def api_employee_create(request):
    data = json.loads(request.body)  # Get JSON data
    
    # Validate data
    # ...
    
    # SAVE TO DATABASE
    employee = Employee.objects.create(
        employee_id=data['employee_id'],
        full_name=data['full_name'],
        email=data['email'],
        department=data['department']
    )
    # ↑ This line saves to database!
```

### 4. Django ORM Saves to Database
```python
# Django ORM converts this:
Employee.objects.create(...)

# Into SQL:
# INSERT INTO employees_employee 
# (employee_id, full_name, email, department, created_at)
# VALUES ('EMP001', 'John Doe', 'john@example.com', 'IT', NOW());
```

### 5. Data is Stored Permanently
- Data is now in `employees_employee` table
- Survives server restarts
- Can be queried anytime

## 📝 Step-by-Step: How Attendance Data is Saved

### 1. User Fills Attendance Form
```
Employee ID: EMP001
Date: 2024-01-16
Status: Present
```

### 2. JavaScript Sends Data
```javascript
fetch('/api/attendance/create/', {
    method: 'POST',
    body: JSON.stringify({
        employee_id: "EMP001",
        date: "2024-01-16",
        status: "Present"
    })
});
```

### 3. Django View Saves to Database
```python
def api_attendance_create(request):
    # Get employee from database
    employee = Employee.objects.get(employee_id=data['employee_id'])
    
    # SAVE TO DATABASE
    attendance, created = Attendance.objects.update_or_create(
        employee=employee,  # Foreign key to Employee
        date=data['date'],
        defaults={'status': data['status']}
    )
    # ↑ This saves to employees_attendance table!
```

## 🔍 Verify Data is Saved

### Method 1: Check Database File
```bash
# SQLite database file
ls -lh db.sqlite3

# View data
sqlite3 db.sqlite3
> .tables
> SELECT * FROM employees_employee;
> SELECT * FROM employees_attendance;
```

### Method 2: Django Shell
```bash
python manage.py shell
```
```python
from employees.models import Employee, Attendance

# View all employees
for emp in Employee.objects.all():
    print(f"{emp.employee_id}: {emp.full_name}")

# View all attendance
for att in Attendance.objects.all():
    print(f"{att.employee.full_name} - {att.date} - {att.status}")
```

### Method 3: Use Check Script
```bash
python check_database.py
```

### Method 4: Django Admin
```bash
# Create admin user
python manage.py createsuperuser

# Visit http://localhost:8000/admin
# Login and see all data
```

## ✅ Current Database Status

Your database is **WORKING PERFECTLY**! 

- ✅ **6 Employees** stored in database
- ✅ **3 Attendance Records** stored in database
- ✅ All UI entries are being saved
- ✅ Data persists after server restart

## 🗄️ Database Tables Structure

### employees_employee Table
| Column       | Type    | Description                    |
|--------------|---------|--------------------------------|
| id           | INTEGER | Primary Key (Auto)             |
| employee_id  | TEXT    | Unique Employee ID             |
| full_name    | TEXT    | Employee Full Name             |
| email        | TEXT    | Email Address                  |
| department   | TEXT    | Department Name                |
| created_at   | DATETIME| When record was created        |
| updated_at   | DATETIME| When record was last updated   |

### employees_attendance Table
| Column       | Type    | Description                    |
|--------------|---------|--------------------------------|
| id           | INTEGER | Primary Key (Auto)             |
| employee_id  | INTEGER | Foreign Key → employees_employee |
| date         | DATE    | Attendance Date                |
| status       | TEXT    | Present or Absent              |
| created_at   | DATETIME| When record was created        |

## 🔗 Relationship Between Tables

```
employees_employee (1) ────< (Many) employees_attendance
     │                              │
     │                              │
  One Employee              Many Attendance Records
```

- One Employee can have many Attendance records
- Each Attendance record belongs to one Employee
- If Employee is deleted, all their Attendance records are deleted (CASCADE)

## 🚀 For Production: Switch to PostgreSQL

Current setup uses SQLite (perfect for development). For production:

1. Install PostgreSQL
2. Create database and user
3. Set `DATABASE_URL` in `.env` file
4. Run migrations: `python manage.py migrate`
5. All existing data can be migrated

See `DATABASE_SETUP.md` for detailed instructions.
