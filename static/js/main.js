// HRMS Lite - Main JavaScript with Real-time Updates

const API_BASE = '';

// Real-time update interval (5 seconds)
const UPDATE_INTERVAL = 5000;
let updateIntervalId = null;

// Toast Notification System
function showToast(message, type = 'info', duration = 3000) {
    const container = document.getElementById('toast-container');
    if (!container) return;
    
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icons = {
        success: 'check_circle',
        error: 'error',
        warning: 'warning',
        info: 'info'
    };
    
    toast.innerHTML = `
        <i class="material-icons toast-icon">${icons[type] || icons.info}</i>
        <div class="toast-content">${message}</div>
        <button class="toast-close" onclick="this.parentElement.remove()">
            <i class="material-icons" style="font-size: 18px;">close</i>
        </button>
    `;
    
    container.appendChild(toast);
    
    // Auto remove after duration
    setTimeout(() => {
        toast.classList.add('hiding');
        setTimeout(() => toast.remove(), 300);
    }, duration);
}

function showError(message) {
    showToast(message, 'error', 5000);
}

function showSuccess(message) {
    showToast(message, 'success', 3000);
}

function showWarning(message) {
    showToast(message, 'warning', 4000);
}

function showInfo(message) {
    showToast(message, 'info', 3000);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric' 
    });
}

// Load Dashboard Stats
async function loadDashboardStats() {
    try {
        const response = await fetch(`${API_BASE}/api/dashboard/stats/`);
        const result = await response.json();
        
        if (result.success) {
            const totalEmployeesEl = document.getElementById('total-employees');
            const totalAttendancesEl = document.getElementById('total-attendances');
            const presentTodayEl = document.getElementById('present-today');
            const attendanceRateEl = document.getElementById('attendance-rate');
            
            if (totalEmployeesEl) {
                totalEmployeesEl.textContent = result.data.total_employees;
            }
            
            if (totalAttendancesEl) {
                totalAttendancesEl.textContent = result.data.total_attendances;
            }
            
            // Present today from API
            if (presentTodayEl) {
                presentTodayEl.textContent = result.data.present_today || 0;
            }
            
            // Calculate attendance rate
            if (result.data.total_employees > 0 && result.data.total_attendances > 0) {
                const rate = Math.round((result.data.total_attendances / (result.data.total_employees * 30)) * 100);
                if (attendanceRateEl) {
                    attendanceRateEl.textContent = rate + '%';
                }
            } else {
                if (attendanceRateEl) {
                    attendanceRateEl.textContent = '0%';
                }
            }
            
            // Display recent attendances
            const recentContainer = document.getElementById('recent-attendances');
            if (recentContainer) {
                if (result.data.recent_attendances.length > 0) {
                    recentContainer.innerHTML = result.data.recent_attendances.slice(0, 5).map(att => `
                        <div class="attendance-item" data-aos="fade-up">
                            <div class="attendance-info">
                                <div class="employee-name">${att.employee_name} (${att.employee_id})</div>
                                <div class="attendance-details">
                                    <span><i class="material-icons">event</i> ${formatDate(att.date)}</span>
                                    <span class="status-badge status-${att.status.toLowerCase()}">${att.status}</span>
                                </div>
                            </div>
                        </div>
                    `).join('');
                } else {
                    recentContainer.innerHTML = '<div class="empty-state"><i class="material-icons">event_busy</i><p>No attendance records yet</p></div>';
                }
            }
        }
    } catch (error) {
        console.error('Error loading dashboard stats:', error);
    }
}

// Load Employees List
async function loadEmployees() {
    const container = document.getElementById('employees-list');
    if (!container) return;
    
    try {
        const response = await fetch(`${API_BASE}/api/employees/`);
        const result = await response.json();
        
        if (result.success) {
            if (result.data.length > 0) {
                container.innerHTML = result.data.map(emp => `
                    <div class="employee-item" data-aos="fade-up">
                        <div class="employee-info">
                            <div class="employee-name">${escapeHtml(emp.full_name)}</div>
                            <div class="employee-details">
                                <span><i class="material-icons">badge</i> ${escapeHtml(emp.employee_id)}</span>
                                <span><i class="material-icons">email</i> ${escapeHtml(emp.email)}</span>
                                <span><i class="material-icons">business</i> ${escapeHtml(emp.department)}</span>
                            </div>
                        </div>
                        <button class="btn btn-danger" onclick="deleteEmployee(${emp.id}, '${escapeHtml(emp.full_name)}')">
                            <i class="material-icons">delete</i> Delete
                        </button>
                    </div>
                `).join('');
            } else {
                container.innerHTML = '<div class="empty-state"><i class="material-icons">people_outline</i><p>No employees added yet. Add your first employee above!</p></div>';
            }
        } else {
            showError(result.error || 'Failed to load employees');
        }
    } catch (error) {
        console.error('Error loading employees:', error);
        showError('Error loading employees: ' + error.message);
    }
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Add Employee
document.getElementById('add-employee-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        employee_id: document.getElementById('employee-id').value.trim(),
        full_name: document.getElementById('full-name').value.trim(),
        email: document.getElementById('email').value.trim(),
        department: document.getElementById('department').value.trim()
    };
    
    try {
        const response = await fetch(`${API_BASE}/api/employees/create/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const result = await response.json();
        
        if (result.success) {
            showSuccess('Employee added successfully!');
            document.getElementById('add-employee-form').reset();
            // Real-time update
            await Promise.all([loadEmployees(), loadDashboardStats()]);
        } else {
            showError(result.error || 'Failed to add employee');
        }
    } catch (error) {
        showError('Error adding employee: ' + error.message);
    }
});

// Delete Employee
async function deleteEmployee(id, name) {
    if (!confirm(`Are you sure you want to delete ${name}?`)) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/api/employees/${id}/delete/`, {
            method: 'DELETE'
        });
        
        const result = await response.json();
        
        if (result.success) {
            showSuccess('Employee deleted successfully!');
            // Real-time update
            await Promise.all([loadEmployees(), loadDashboardStats()]);
        } else {
            showError(result.error || 'Failed to delete employee');
        }
    } catch (error) {
        showError('Error deleting employee: ' + error.message);
    }
}

// Load Attendance List
async function loadAttendance(employeeId = null, date = null) {
    const container = document.getElementById('attendance-list');
    if (!container) return;
    
    try {
        let url = `${API_BASE}/api/attendance/`;
        if (employeeId) {
            url = `${API_BASE}/api/attendance/${employeeId}/`;
        }
        
        const params = new URLSearchParams();
        if (date) params.append('date', date);
        if (employeeId && !url.includes(employeeId + '/')) {
            params.append('employee_id', employeeId);
        }
        
        if (params.toString()) {
            url += '?' + params.toString();
        }
        
        const response = await fetch(url);
        const result = await response.json();
        
        if (result.success) {
            if (result.data.length > 0) {
                // Group by employee and calculate present days
                const employeeStats = {};
                result.data.forEach(att => {
                    if (!employeeStats[att.employee_id]) {
                        employeeStats[att.employee_id] = {
                            name: att.employee_name,
                            id: att.employee_id,
                            records: [],
                            presentCount: 0
                        };
                    }
                    employeeStats[att.employee_id].records.push(att);
                    if (att.status === 'Present') {
                        employeeStats[att.employee_id].presentCount++;
                    }
                });
                
                container.innerHTML = Object.values(employeeStats).map(emp => `
                    <div class="employee-attendance-group" data-aos="fade-up">
                        <div class="employee-header">
                            <strong>${escapeHtml(emp.name)} (${escapeHtml(emp.id)})</strong>
                            <span class="present-days">
                                <i class="material-icons">check_circle</i> ${emp.presentCount} Present Days
                            </span>
                        </div>
                        <div class="attendance-records">
                            ${emp.records.map(att => `
                                <div class="attendance-item">
                                    <div class="attendance-info">
                                        <div class="employee-name">${formatDate(att.date)}</div>
                                        <div class="attendance-details">
                                            <span class="status-badge status-${att.status.toLowerCase()}">${att.status}</span>
                                        </div>
                                    </div>
                                </div>
                            `).join('')}
                        </div>
                    </div>
                `).join('');
            } else {
                container.innerHTML = '<div class="empty-state"><i class="material-icons">event_busy</i><p>No attendance records found</p></div>';
            }
        } else {
            showError(result.error || 'Failed to load attendance');
        }
    } catch (error) {
        console.error('Error loading attendance:', error);
        showError('Error loading attendance: ' + error.message);
    }
}

// Mark Attendance
document.getElementById('mark-attendance-form')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        employee_id: document.getElementById('attendance-employee-id').value.trim(),
        date: document.getElementById('attendance-date').value,
        status: document.getElementById('attendance-status').value
    };
    
    try {
        const response = await fetch(`${API_BASE}/api/attendance/create/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const result = await response.json();
        
        if (result.success) {
            showSuccess(result.message || 'Attendance marked successfully!');
            document.getElementById('mark-attendance-form').reset();
            // Set today's date
            const today = new Date().toISOString().split('T')[0];
            document.getElementById('attendance-date').value = today;
            // Real-time update
            await Promise.all([loadAttendance(), loadDashboardStats()]);
        } else {
            showError(result.error || 'Failed to mark attendance');
        }
    } catch (error) {
        showError('Error marking attendance: ' + error.message);
    }
});

// Filter Attendance
document.getElementById('filter-attendance-btn')?.addEventListener('click', () => {
    const employeeId = document.getElementById('filter-employee-id').value.trim();
    const date = document.getElementById('filter-date').value;
    
    loadAttendance(employeeId || null, date || null);
});

// Clear Filter
document.getElementById('clear-filter-btn')?.addEventListener('click', () => {
    document.getElementById('filter-employee-id').value = '';
    document.getElementById('filter-date').value = '';
    loadAttendance();
});

// Navigation
document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', (e) => {
        e.preventDefault();
        const targetSection = item.getAttribute('data-section');
        
        // Update active nav
        document.querySelectorAll('.nav-item').forEach(nav => nav.classList.remove('active'));
        item.classList.add('active');
        
        // Show/hide sections
        document.querySelectorAll('.section').forEach(section => {
            section.classList.remove('active-section');
        });
        
        if (targetSection === 'dashboard') {
            document.getElementById('dashboard-section')?.classList.add('active-section');
        } else if (targetSection === 'employees') {
            document.getElementById('employees-section')?.classList.add('active-section');
        } else if (targetSection === 'attendance') {
            document.getElementById('attendance-section')?.classList.add('active-section');
        }
    });
});

// Real-time Updates
function startRealTimeUpdates() {
    // Update every 5 seconds
    updateIntervalId = setInterval(() => {
        loadDashboardStats();
        loadEmployees();
        loadAttendance();
    }, UPDATE_INTERVAL);
}

function stopRealTimeUpdates() {
    if (updateIntervalId) {
        clearInterval(updateIntervalId);
        updateIntervalId = null;
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    // Set today's date as default for attendance date
    const today = new Date().toISOString().split('T')[0];
    const attendanceDateInput = document.getElementById('attendance-date');
    if (attendanceDateInput) {
        attendanceDateInput.value = today;
    }
    
    // Load initial data
    loadDashboardStats();
    loadEmployees();
    loadAttendance();
    
    // Start real-time updates
    startRealTimeUpdates();
    
    // Show dashboard by default
    document.getElementById('dashboard-section')?.classList.add('active-section');
});

// Stop updates when page is hidden
document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
        stopRealTimeUpdates();
    } else {
        startRealTimeUpdates();
        // Refresh data when page becomes visible
        loadDashboardStats();
        loadEmployees();
        loadAttendance();
    }
});
