from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/employees/', views.api_employees_list, name='api_employees_list'),
    path('api/employees/create/', views.api_employee_create, name='api_employee_create'),
    path('api/employees/<int:employee_id>/delete/', views.api_employee_delete, name='api_employee_delete'),
    path('api/attendance/', views.api_attendance_list, name='api_attendance_list'),
    path('api/attendance/<int:employee_id>/', views.api_attendance_list, name='api_attendance_list_by_employee'),
    path('api/attendance/create/', views.api_attendance_create, name='api_attendance_create'),
    path('api/dashboard/stats/', views.api_dashboard_stats, name='api_dashboard_stats'),
]
