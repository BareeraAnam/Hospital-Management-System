from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from .models import *
from .serializers import *
from .services import *
from .serializers import RegisterSerializer

#  REGISTER VIEW
class RegisterView(APIView):

    def post(self, request):
        data = request.data

        user = User.objects.create_user(
            username=data['username'],
            email=data['email'],
            password=data['password'],  
            role=data.get('role', 'patient')
        )

        return Response({"message": "User registered successfully"})
    
    
# LOGIN VIEW
class LoginView(APIView):
    def post(self, request):
        user = authenticate(
            username=request.data['username'],
            password=request.data['password']
        )

        if user:
            return Response({"msg": "Login success"})
        return Response({"error": "Invalid credentials"}, status=400)


#  PATIENT CREATE + LIST
class PatientView(APIView):
    def get(self, request):
        patients = Patient.objects.all()
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


#  DOCTOR LIST
class DoctorView(APIView):
    def get(self, request):
        doctors = Doctor.objects.all()
        serializer = DoctorSerializer(doctors, many=True)
        return Response(serializer.data)


#  BOOK APPOINTMENT
class BookAppointmentView(APIView):
    def post(self, request):
        try:
            appointment = create_appointment(request.data)
            return Response({"msg": "Appointment booked"})
        except Exception as e:
            return Response({"error": str(e)}, status=400)


#  LIST APPOINTMENTS
class AppointmentListView(APIView):
    def get(self, request):
        appointments = Appointment.objects.all()
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)


#  UPDATE APPOINTMENT STATUS
class UpdateAppointmentStatusView(APIView):
    def patch(self, request, pk):
        try:
            appointment = Appointment.objects.get(id=pk)
            appointment.status = request.data.get('status')
            appointment.save()
            return Response({"msg": "Status updated"})
        except Appointment.DoesNotExist:
            return Response({"error": "Not found"}, status=404)


#  PRESCRIPTION CREATE
class PrescriptionView(APIView):

    def get(self, request):
        prescriptions = Prescription.objects.all()
        serializer = PrescriptionSerializer(prescriptions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PrescriptionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


#  INVOICE CREATE
class InvoiceView(APIView):

    def get(self, request):
        invoices = Invoice.objects.all()
        serializer = InvoiceSerializer(invoices, many=True)
        return Response(serializer.data)

    def post(self, request):
        invoice = Invoice.objects.create(**request.data)

        generate_invoice(invoice)

        return Response({"msg": "Invoice created"})


class LabReportView(APIView):

    def get(self, request):
        reports = LabReport.objects.all()
        serializer = LabReportSerializer(reports, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LabReportSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)