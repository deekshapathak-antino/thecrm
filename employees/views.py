from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.utils.dateparse import parse_date
from datetime import datetime, date
import json

from .models import Employee, Attendance


def index(request):
    """Main dashboard view"""
    return render(request, 'employees/index.html')


@require_http_methods(["GET"])
def api_employees_list(request):
    """Get list of all employees"""
    try:
        employees = Employee.objects.all()
        data = [{
            'id': emp.id,
            'employee_id': emp.employee_id,
            'full_name': emp.full_name,
            'email': emp.email,
            'department': emp.department,
            'created_at': emp.created_at.isoformat(),
        } for emp in employees]
        
        return JsonResponse({
            'success': True,
            'data': data,
            'count': len(data)
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@require_http_methods(["POST"])
@csrf_exempt
def api_employee_create(request):
    """Create a new employee"""
    try:
        data = json.loads(request.body)
        
        # Validation
        required_fields = ['employee_id', 'full_name', 'email', 'department']
        for field in required_fields:
            if field not in data or not data[field] or not str(data[field]).strip():
                return JsonResponse({
                    'success': False,
                    'error': f'{field.replace("_", " ").title()} is required'
                }, status=400)
        
        # Email validation
        email = data['email'].strip()
        if '@' not in email or '.' not in email.split('@')[1]:
            return JsonResponse({
                'success': False,
                'error': 'Invalid email format'
            }, status=400)
        
        # Create employee
        employee = Employee.objects.create(
            employee_id=data['employee_id'].strip(),
            full_name=data['full_name'].strip(),
            email=email,
            department=data['department'].strip()
        )
        
        return JsonResponse({
            'success': True,
            'data': {
                'id': employee.id,
                'employee_id': employee.employee_id,
                'full_name': employee.full_name,
                'email': employee.email,
                'department': employee.department,
                'created_at': employee.created_at.isoformat(),
            }
        }, status=201)
        
    except IntegrityError:
        return JsonResponse({
            'success': False,
            'error': 'Employee ID already exists'
        }, status=400)
    except ValidationError as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=400)
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@require_http_methods(["DELETE"])
@csrf_exempt
def api_employee_delete(request, employee_id):
    """Delete an employee"""
    try:
        employee = Employee.objects.get(id=employee_id)
        employee.delete()
        
        return JsonResponse({
            'success': True,
            'message': 'Employee deleted successfully'
        })
    except Employee.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'Employee not found'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@require_http_methods(["GET"])
def api_attendance_list(request, employee_id=None):
    """Get attendance records"""
    try:
        # Parse query parameters
        date_filter = request.GET.get('date', None)
        employee_filter = request.GET.get('employee_id', None)
        
        # Build query
        attendances = Attendance.objects.select_related('employee').all()
        
        if employee_id:
            attendances = attendances.filter(employee_id=employee_id)
        elif employee_filter:
            try:
                emp = Employee.objects.get(employee_id=employee_filter)
                attendances = attendances.filter(employee=emp)
            except Employee.DoesNotExist:
                return JsonResponse({
                    'success': False,
                    'error': 'Employee not found'
                }, status=404)
        
        if date_filter:
            try:
                filter_date = parse_date(date_filter)
                if filter_date:
                    attendances = attendances.filter(date=filter_date)
            except ValueError:
                return JsonResponse({
                    'success': False,
                    'error': 'Invalid date format. Use YYYY-MM-DD'
                }, status=400)
        
        data = [{
            'id': att.id,
            'employee_id': att.employee.employee_id,
            'employee_name': att.employee.full_name,
            'date': att.date.isoformat(),
            'status': att.status,
            'created_at': att.created_at.isoformat(),
        } for att in attendances]
        
        return JsonResponse({
            'success': True,
            'data': data,
            'count': len(data)
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@require_http_methods(["POST"])
@csrf_exempt
def api_attendance_create(request):
    """Mark attendance for an employee"""
    try:
        data = json.loads(request.body)
        
        # Validation
        required_fields = ['employee_id', 'date', 'status']
        for field in required_fields:
            if field not in data or not data[field]:
                return JsonResponse({
                    'success': False,
                    'error': f'{field.replace("_", " ").title()} is required'
                }, status=400)
        
        # Get employee
        try:
            employee = Employee.objects.get(employee_id=data['employee_id'].strip())
        except Employee.DoesNotExist:
            return JsonResponse({
                'success': False,
                'error': 'Employee not found'
            }, status=404)
        
        # Parse date
        try:
            attendance_date = parse_date(data['date'])
            if not attendance_date:
                raise ValueError('Invalid date format')
        except (ValueError, TypeError):
            return JsonResponse({
                'success': False,
                'error': 'Invalid date format. Use YYYY-MM-DD'
            }, status=400)
        
        # Validate status
        valid_statuses = ['Present', 'Absent']
        status = data['status'].strip()
        if status not in valid_statuses:
            return JsonResponse({
                'success': False,
                'error': f'Status must be one of: {", ".join(valid_statuses)}'
            }, status=400)
        
        # Create or update attendance
        attendance, created = Attendance.objects.update_or_create(
            employee=employee,
            date=attendance_date,
            defaults={'status': status}
        )
        
        return JsonResponse({
            'success': True,
            'data': {
                'id': attendance.id,
                'employee_id': attendance.employee.employee_id,
                'employee_name': attendance.employee.full_name,
                'date': attendance.date.isoformat(),
                'status': attendance.status,
                'created_at': attendance.created_at.isoformat(),
            },
            'message': 'Attendance marked successfully' if created else 'Attendance updated successfully'
        }, status=201)
        
    except IntegrityError:
        return JsonResponse({
            'success': False,
            'error': 'Attendance record already exists for this employee and date'
        }, status=400)
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@require_http_methods(["GET"])
def api_dashboard_stats(request):
    """Get dashboard statistics"""
    try:
        from datetime import date as date_obj
        
        total_employees = Employee.objects.count()
        total_attendances = Attendance.objects.count()
        today = date_obj.today()
        
        # Count present today
        present_today = Attendance.objects.filter(
            date=today,
            status='Present'
        ).count()
        
        # Count present days per employee
        present_counts = {}
        attendances = Attendance.objects.filter(status='Present').select_related('employee')
        for att in attendances:
            emp_id = att.employee.employee_id
            present_counts[emp_id] = present_counts.get(emp_id, 0) + 1
        
        # Recent attendances (last 10)
        recent_attendances = Attendance.objects.select_related('employee').order_by('-date', '-created_at')[:10]
        recent_data = [{
            'employee_id': att.employee.employee_id,
            'employee_name': att.employee.full_name,
            'date': att.date.isoformat(),
            'status': att.status,
        } for att in recent_attendances]
        
        return JsonResponse({
            'success': True,
            'data': {
                'total_employees': total_employees,
                'total_attendances': total_attendances,
                'present_today': present_today,
                'present_counts': present_counts,
                'recent_attendances': recent_data,
            }
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)
