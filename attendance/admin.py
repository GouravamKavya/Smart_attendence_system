
# Register your models here.
from django.contrib import admin
# from .models import ActiveQR
from .models import Student, Faculty, Subject, AttendanceRecord
from .models import ActiveLink

admin.site.register(Student)
admin.site.register(Faculty)
admin.site.register(Subject)
admin.site.register(AttendanceRecord)
# admin.site.register(ActiveQR)

admin.site.register(ActiveLink)
