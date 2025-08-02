# 🎓 Smart Attendance System

A web-based Smart Attendance System built using **Django**, integrating **face recognition**, **location capture**, and **faculty-student login**. This system is designed to improve accuracy and efficiency in recording attendance.

---

## 📌 Features

- 👨‍🏫 Faculty login and dashboard
- 👨‍🎓 Student registration with face photo
- 📸 Face recognition for attendance using webcam
- 📍 Auto-detects student location during attendance
- 🔗 Faculty can generate secure attendance links
- ✅ Students can submit attendance only when link is active
- 🔐 Secure with session management
- 📊 Attendance records by subject and percentage

---

## 🛠️ Technologies Used

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Face Recognition:** `face_recognition` (OpenCV wrapper)
- **Geolocation API:** Nominatim / Google Maps (optional)
- **Database:** SQLite (default, can switch to MySQL/PostgreSQL)
- **Other Tools:** VS Code, Git, GitHub

---

## 📸 Screenshots

| Feature              | Screenshot |
|----------------------|------------|
| Faculty Dashboard    | *Add here* |
| Student Login        | *Add here* |
| Attendance Scan Page | *Add here* |


---

## 🚀 How to Run Locally

1. **Clone the repository**


git clone https://github.com/GouravamKavya/Smart_attendence_system.git
cd smart-attendance-system

2.Set up Virtual Environment (optional but recommended)
python -m venv env
env/bin/activate 

3.Install requirements
pip install -r requirements.txt

4.Run migrations
python manage.py makemigrations
python manage.py migrate

5.Start the server
python manage.py runserver

6.Open in browser
http://127.0.0.1:8000



