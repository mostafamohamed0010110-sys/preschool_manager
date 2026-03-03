from django.urls import path
from .views import *

urlpatterns = [
    path('', HomeView.as_view(), name='home'),

    # Child URLs
    path('children/', ChildListView.as_view(), name='child-list'),
    path('children/add/', ChildCreateView.as_view(), name='child-add'),
    path('children/<int:pk>/edit/', ChildUpdateView.as_view(), name='child-edit'),
    path('children/<int:pk>/delete/', ChildDeleteView.as_view(), name='child-delete'),

    # Activity URLs
    path('activities/', ActivityListView.as_view(), name='activity-list'),
    path('activities/add/', ActivityCreateView.as_view(), name='activity-add'),
    path('activities/<int:pk>/edit/', ActivityUpdateView.as_view(), name='activity-edit'),
    path('activities/<int:pk>/delete/', ActivityDeleteView.as_view(), name='activity-delete'),

    # Session URLs
    path('sessions/', SessionListView.as_view(), name='session-list'),
    path('sessions/add/', SessionCreateView.as_view(), name='session-add'),
    path('sessions/<int:pk>/edit/', SessionUpdateView.as_view(), name='session-edit'),
    path('sessions/<int:pk>/delete/', SessionDeleteView.as_view(), name='session-delete'),

    # Attendance URLs
    path('attendances/', AttendanceListView.as_view(), name='attendance-list'),
    path('attendances/add/', AttendanceCreateView.as_view(), name='attendance-add'),
    path('attendances/<int:pk>/edit/', AttendanceUpdateView.as_view(), name='attendance-edit'),
    path('attendances/<int:pk>/delete/', AttendanceDeleteView.as_view(), name='attendance-delete'),
]