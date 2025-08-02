


#     return render(request, 'attendance/student_register.html', {'form': form})
from django.contrib.auth.hashers import make_password
from django.shortcuts import render,get_object_or_404, redirect
from .forms import StudentRegistrationForm
import face_recognition
import os
import numpy as np
from django.conf import settings
from .forms import QRCodeForm
import qrcode
from io import BytesIO
import base64
from django.contrib.auth.decorators import login_required
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import AttendanceRecord, Student,Subject
from datetime import datetime
from django.contrib import messages
from .models import Student, Faculty
from .forms import StudentLoginForm, FacultyLoginForm
from .forms import FacultyRegistrationForm
# from .models import ActiveQR
import uuid
from .models import ActiveLink
from django.urls import reverse
import math
from django.utils import timezone

from django.db.models import Count, Q
from attendance.models import Faculty, AttendanceRecord, Subject
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import F
from django.shortcuts import render, redirect
from .forms import FacultyLoginForm
from .models import Faculty
from django.utils.crypto import get_random_string



# @login_required
def view_attendance_records(request):
    # Dummy data, replace with your DB query
    attendance_data = []  # or: Attendance.objects.filter(faculty=request.user)
    return render(request, 'attendance/view_records.html', {'records': attendance_data})

def home(request):
    return render(request, 'attendance/home.html')


def student_register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save(commit=False)

            # ✅ Hash the password before saving
            student.password = make_password(form.cleaned_data['password'])

            # Save uploaded photo temporarily
            photo = request.FILES['photo']
            temp_path = os.path.join(settings.MEDIA_ROOT, 'temp_photo.jpg')
            with open(temp_path, 'wb+') as f:
                for chunk in photo.chunks():
                    f.write(chunk)

            # Process face encoding
            try:
                image = face_recognition.load_image_file(temp_path)
                encodings = face_recognition.face_encodings(image)

                if encodings:
                    student.registered_face_encoding = np.array2string(encodings[0])
                    student.save()
                    os.remove(temp_path)
                    return redirect('register_success')
                else:
                    os.remove(temp_path)
                    form.add_error(None, "❌ No face detected. Please upload a clear photo.")
            except Exception as e:
                form.add_error(None, f"Error processing image: {e}")
    else:
        form = StudentRegistrationForm()

    return render(request, 'attendance/student_register.html', {'form': form})

@login_required
def scan_qr(request):
    return render(request, 'attendance/scan_qr.html')

# @csrf_exempt
def student_login(request):
    if request.method == 'POST':
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                student = Student.objects.get(email=email, password=password)
                request.session['student_email'] = student.email  # Save email
                request.session['student_id'] = student.id        # ✅ Save ID as well
                return redirect('student_dashboard')
            except Student.DoesNotExist:
                form.add_error(None, "Invalid credentials ❌")
    else:
        form = StudentLoginForm()

    return render(request, 'attendance/student_login.html', {'form': form})
def student_logout(request):
    request.session.flush()
    return redirect('student_login')






def faculty_login(request):
    error = ''
    if request.method == 'POST':
        form = FacultyLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            try:
                # Check if faculty with matching credentials exists
                faculty = Faculty.objects.get(email=email, password=password)
                request.session['faculty_id'] = faculty.id  # Save session
                return redirect('faculty_dashboard')  # Use named route instead of direct template render
            except Faculty.DoesNotExist:
                error = "Invalid email or password"
    else:
        form = FacultyLoginForm()
        
    return render(request, 'attendance/faculty_login.html', {
        'form': form,
        'error': error
    })


def faculty_register(request):
    if request.method == 'POST':
        form = FacultyRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('faculty_login')  # after successful registration
    else:
        form = FacultyRegistrationForm()
    return render(request, 'attendance/faculty_register.html', {'form': form})

def faculty_dashboard(request):
    # assuming you're storing faculty id in session after login
    faculty_id = request.session.get('faculty_id')
    faculty = Faculty.objects.get(id=faculty_id)
    return render(request, 'attendance/faculty_dashboard.html', {'faculty': faculty})
  
    

def student_dashboard(request):
    if 'student_email' not in request.session:
        return redirect('student_login')  # ✅ force login if sessi
    student = get_object_or_404(Student, email=request.session['student_email'])
    try:
        active_link = ActiveLink.objects.latest('created_at')
    except ActiveLink.DoesNotExist:
        active_link = None

    attendance_records = AttendanceRecord.objects.filter(student=student)

    from django.db.models import Count
    subject_summary = attendance_records.values('subject__name').annotate(
        total=Count('id'),
        present=Count('id', filter=F('status') == 'Present'),
    )

    # Compute attendance percentage
    summary_with_percentage = []
    for record in subject_summary:
        total = record['total']
        present = record['present']
        percentage = (present / total) * 100 if total > 0 else 0
        summary_with_percentage.append({
            'subject': record['subject__name'],
            'total': total,
            'present': present,
            'percentage': round(percentage, 2),
        })
   
    return render(request, 'attendance/student_dashboard.html', {
        'student': student,
        'active_link': active_link,
        'attendance_summary': summary_with_percentage,
        
    
    })


def scan_link(request, unique_code):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')  # ✅ avoid KeyError

    student = get_object_or_404(Student, id=student_id)
    active_link = get_object_or_404(ActiveLink, link=unique_code)

    if request.method == 'POST':
        uploaded_photo = request.FILES.get('photo')

        if uploaded_photo:
            from tempfile import NamedTemporaryFile
            temp_img = NamedTemporaryFile(delete=False)
            for chunk in uploaded_photo.chunks():
                temp_img.write(chunk)
            temp_img.close()

            import face_recognition
            import numpy as np
            from django.utils import timezone

            img = face_recognition.load_image_file(temp_img.name)
            encodings = face_recognition.face_encodings(img)

            if encodings:
                current_encoding = encodings[0]
                try:
                    stored_encoding = np.fromstring(student.registered_face_encoding[1:-1], sep=' ')
                    match = face_recognition.compare_faces([stored_encoding], current_encoding)[0]
                    if match:
                        AttendanceRecord.objects.create(
                            student=student,
                            subject=active_link.subject,
                            date=active_link.date,
                            time=timezone.now().time(),
                            hour=int(active_link.period),
                            # location='Link attendance',
                            location = request.POST.get('location', 'Unknown'),

                            face_matched=True
                        )
                        return render(request, 'attendance/scan_success.html', {'message': "✅ Attendance marked successfully!"})
                    else:
                        return render(request, 'attendance/scan_fail.html', {'message': "❌ Face mismatch. Please try again."})
                except Exception as e:
                    return render(request, 'attendance/scan_fail.html', {'message': f"❌ Error: {e}"})
            else:
                return render(request, 'attendance/scan_fail.html', {'message': "❌ No face detected. Try again."})

    return render(request, 'attendance/scan_link.html', {
        'student': student,
        'active_link': active_link
    })

def generate_link(request):
    link_url = None

    if request.method == 'POST':
        form = QRCodeForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            date = form.cleaned_data['date']
            period = form.cleaned_data['period']

            # Delete previous active links (optional)
            ActiveLink.objects.all().delete()

            # Generate unique link code
            unique_code = get_random_string(12)

            # Create new ActiveLink
            new_link = ActiveLink.objects.create(
                subject=subject,
                date=date,
                period=period,
                link=unique_code
            )

            # Get full link
            link_url = request.build_absolute_uri(
                reverse('scan_link', args=[unique_code])
            )

            # ✅ Render success or display the link
            return render(request, 'attendance/faculty_link.html', {
                'form': form,
                'link_url': link_url
            })
    else:
        form = QRCodeForm()

    return render(request, 'attendance/faculty_link.html', {'form': form})

from attendance.models import AttendanceRecord

def view_attendance_records(request):
    records = AttendanceRecord.objects.all().order_by('-date', '-time')  # remove filters for now
    return render(request, 'attendance/view_records.html', {'records': records})
