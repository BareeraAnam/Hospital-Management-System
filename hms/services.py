from .models import Appointment
from .models import *
from django.core.exceptions import ValidationError


#  REGISTER USER
def register_user(data):
    return User.objects.create_user(
        username=data['username'],
        email=data.get('email'),
        password=data['password'],
        role=data['role']
    )


#  CREATE APPOINTMENT
def create_appointment(data):
    doctor = Doctor.objects.get(id=data['doctor'])
    patient = Patient.objects.get(id=data['patient'])
    date = data['date']
    time = data['time']

    #  Check duplicate booking
    if Appointment.objects.filter(
        doctor=doctor,
        date=date,
        time=time
    ).exists():
        raise Exception("This slot is already booked")

    #  Create appointment
    return Appointment.objects.create(
        doctor=doctor,
        patient=patient,
        date=date,
        time=time
    )


# UPDATE APPOINTMENT STATUS
def update_appointment_status(appointment_id, status):
    appointment = Appointment.objects.get(id=appointment_id)
    appointment.status = status
    appointment.save()
    return appointment


#  GENERATE INVOICE
def generate_invoice(invoice):
    #  Abhi simple print (later PDF add karenge)
    print(f"Invoice {invoice.id} generated successfully")


#  CALCULATE BILL
def calculate_bill(appointment):
    #  Simple logic (future me improve kar sakte ho)
    return 1000  # fixed amount


#  CREATE PRESCRIPTION
def create_prescription(data):
    return Prescription.objects.create(**data)


#  CREATE LAB REPORT
def create_lab_report(data):
    return LabReport.objects.create(**data)

