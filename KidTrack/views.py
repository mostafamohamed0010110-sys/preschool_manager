from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView,TemplateView
from django.urls import reverse_lazy
from .models import Child, Activity, Session, Attendance
from .forms import ChildForm, ActivityForm, SessionForm, AttendanceForm

# Create your views here.
# List all children
class HomeView(TemplateView):
    template_name = "KidTrack/home.html"

class ChildListView(ListView):
    model = Child
    template_name = 'KidTrack/child_list.html'
    context_object_name = 'children'

# Create a new child
class ChildCreateView(CreateView):
    model = Child
    form_class = ChildForm
    template_name = 'KidTrack/child_form.html'
    success_url = reverse_lazy('child-list')

# Update child
class ChildUpdateView(UpdateView):
    model = Child
    form_class = ChildForm
    template_name = 'KidTrack/child_form.html'
    success_url = reverse_lazy('child-list')

# Delete child
class ChildDeleteView(DeleteView):
    model = Child
    template_name = 'KidTrack/child_confirm_delete.html'
    success_url = reverse_lazy('child-list')


class ActivityListView(ListView):
    model = Activity
    template_name = 'KidTrack/activity_list.html'
    context_object_name = 'activities'

class ActivityCreateView(CreateView):
    model = Activity
    form_class = ActivityForm
    template_name = 'KidTrack/activity_form.html'
    success_url = reverse_lazy('activity-list')

class ActivityUpdateView(UpdateView):
    model = Activity
    form_class = ActivityForm
    template_name = 'KidTrack/activity_form.html'
    success_url = reverse_lazy('activity-list')

class ActivityDeleteView(DeleteView):
    model = Activity
    template_name = 'KidTrack/activity_confirm_delete.html'
    success_url = reverse_lazy('activity-list')



class SessionListView(ListView):
    model = Session
    template_name = 'KidTrack/session_list.html'
    context_object_name = 'sessions'

class SessionCreateView(CreateView):
    model = Session
    form_class = SessionForm
    template_name = 'KidTrack/session_form.html'
    success_url = reverse_lazy('session-list')

class SessionUpdateView(UpdateView):
    model = Session
    form_class = SessionForm
    template_name = 'KidTrack/session_form.html'
    success_url = reverse_lazy('session-list')

class SessionDeleteView(DeleteView):
    model = Session
    template_name = 'KidTrack/session_confirm_delete.html'
    success_url = reverse_lazy('session-list')


class AttendanceListView(ListView):
    model = Attendance
    template_name = 'KidTrack/attendance_list.html'
    context_object_name = 'attendances'

class AttendanceCreateView(CreateView):
    model = Attendance
    form_class = AttendanceForm
    template_name = 'KidTrack/attendance_form.html'
    success_url = reverse_lazy('attendance-list')

class AttendanceUpdateView(UpdateView):
    model = Attendance
    form_class = AttendanceForm
    template_name = 'KidTrack/attendance_form.html'
    success_url = reverse_lazy('attendance-list')

class AttendanceDeleteView(DeleteView):
    model = Attendance
    template_name = 'KidTrack/attendance_confirm_delete.html'
    success_url = reverse_lazy('attendance-list')          
