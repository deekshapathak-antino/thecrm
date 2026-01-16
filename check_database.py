#!/usr/bin/env python
"""
Script to check database connection and view all records
Run: python check_database.py
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hrms_lite.settings')
django.setup()

from employees.models import Employee, Attendance
from django.db import connection

print("=" * 60)
print("CRM HRMS Portal - Database Status")
print("=" * 60)
print()

# Check database connection
try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        db_name = connection.settings_dict['NAME']
        db_engine = connection.settings_dict['ENGINE']
        print(f"✅ Database Connected Successfully!")
        print(f"   Engine: {db_engine}")
        print(f"   Database: {db_name}")
except Exception as e:
    print(f"❌ Database Connection Error: {e}")
    exit(1)

print()
print("-" * 60)
print("EMPLOYEE RECORDS")
print("-" * 60)

employees = Employee.objects.all()
total_employees = employees.count()

if total_employees == 0:
    print("   No employees found in database.")
    print("   Add employees through the UI to see them here.")
else:
    print(f"   Total Employees: {total_employees}")
    print()
    for emp in employees:
        print(f"   • ID: {emp.employee_id}")
        print(f"     Name: {emp.full_name}")
        print(f"     Email: {emp.email}")
        print(f"     Department: {emp.department}")
        print(f"     Created: {emp.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print()

print("-" * 60)
print("ATTENDANCE RECORDS")
print("-" * 60)

attendances = Attendance.objects.select_related('employee').all()
total_attendances = attendances.count()

if total_attendances == 0:
    print("   No attendance records found in database.")
    print("   Mark attendance through the UI to see records here.")
else:
    print(f"   Total Attendance Records: {total_attendances}")
    print()
    for att in attendances[:10]:  # Show first 10
        print(f"   • Employee: {att.employee.employee_id} ({att.employee.full_name})")
        print(f"     Date: {att.date}")
        print(f"     Status: {att.status}")
        print(f"     Created: {att.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print()
    
    if total_attendances > 10:
        print(f"   ... and {total_attendances - 10} more records")

print()
print("=" * 60)
print("✅ Database check complete!")
print("=" * 60)
print()
print("How to add data:")
print("  1. Open http://localhost:8000 in your browser")
print("  2. Fill the 'Add Employee' form and submit")
print("  3. Fill the 'Mark Attendance' form and submit")
print("  4. Run this script again to see the new data")
print()
