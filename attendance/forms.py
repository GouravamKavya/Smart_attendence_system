from django import forms
from .models import Student
from .models import Subject
from .models import Faculty


class StudentRegistrationForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'roll_number', 'photo','password']
class QRCodeForm(forms.Form):
    subject = forms.ModelChoiceField(queryset=Subject.objects.all())
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    period = forms.CharField(max_length=10)
class StudentLoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput(), label="Password")

class FacultyLoginForm(forms.Form):
    email = forms.EmailField(label='Email')
    password = forms.CharField(widget=forms.PasswordInput, label='Password')

class FacultyRegistrationForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = ['name', 'email', 'password', 'subjects']
        widgets = {
            'password': forms.PasswordInput(),
            'subjects': forms.CheckboxSelectMultiple(),  # allow multi-subject selection
        }