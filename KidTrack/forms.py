from django import forms
from .models import Child,Activity,Session,Attendance
class ChildForm(forms.ModelForm):
    class Meta:
        model= Child
        fields= "__all__"

class ActivityForm(forms.ModelForm):
    class Meta:
        model= Activity
        fields= "__all__"

class SessionForm(forms.ModelForm):
    class Meta:
        model=Session
        fields= "__all__"

class AttendanceForm(forms.ModelForm):
    class Meta:
        model=Attendance
        fields= "__all__"        