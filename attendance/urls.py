from django.shortcuts import render

from django.urls import path

from . import views
from .views import (
    # student_register,  scan_qr, mark_attendance,
    # student_dashboard, faculty_dashboard,
    generate_link, scan_link  # ✅ import your new views
)
# from .views import mark_attendance
# from .views import generate_link, scan_link  # 👈 Add this


urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.student_register, name='student_register'),
    path('register/success/', lambda request: render(request, 'attendance/success.html'), name='register_success'),
    
    path('student/scan/', views.scan_qr, name='scan_qr'),
   
    path('student/login/', views.student_login, name='student_login'),
    path('faculty/login/', views.faculty_login, name='faculty_login'),
    path('faculty/register/', views.faculty_register, name='faculty_register'),
    path('faculty/link/', generate_link, name='generate_link'),
    path('attendance/link/<str:unique_code>/', scan_link, name='scan_link'),
    path('faculty/dashboard/', views.faculty_dashboard, name='faculty_dashboard'),

    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/logout/', views.student_logout, name='student_logout'),
    path('faculty/attendance/records/', views.view_attendance_records, name='view_attendance_records'),
]
