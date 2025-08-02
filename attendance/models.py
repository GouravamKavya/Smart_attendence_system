from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone




class Faculty(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    subjects = models.ManyToManyField('Subject')

    def __str__(self):
        return self.name
class Student(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE,null=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    photo = models.ImageField(upload_to='student_photos/')
    registered_face_encoding = models.TextField(null=True, blank=True)  # for face_recognition

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)

    def __str__(self):
        return self.name


class AttendanceRecord(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    time = models.TimeField(auto_now_add=True)
    hour = models.IntegerField(null=True) 
    location = models.CharField(max_length=255, null=True, blank=True)
    face_matched = models.BooleanField(default=False)
    # latitude = models.FloatField(null=True, blank=True)
    # longitude = models.FloatField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.student.name} - {self.subject.name} - {self.date}"

# class ActiveQR(models.Model):
#     subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
#     date = models.DateField()
#     period = models.CharField(max_length=10)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.subject.code} - {self.date} - {self.period}"
# models.py
class ActiveLink(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    date = models.DateField()
    period = models.CharField(max_length=10)
    unique_code = models.CharField(max_length=100, unique=True)  # used to validate access
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return f"{self.subject.name} | {self.date} | {self.period}"
