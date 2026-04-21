# hms/urls.py

from django.urls import path
from .views import *
urlpatterns = [
    
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('patients/', PatientView.as_view()),
    path('doctors/', DoctorView.as_view()),
    path('appointments/book/', BookAppointmentView.as_view()),
    path('appointments/', AppointmentListView.as_view()),
    path('appointments/<int:pk>/status/', UpdateAppointmentStatusView.as_view()),
    path('prescriptions/', PrescriptionView.as_view()),
    path('invoices/', InvoiceView.as_view()),
    path('labreports/', LabReportView.as_view()),
]