from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import *


# 🔐 User Admin
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'role')
    list_filter = ('role',)
    search_fields = ('username', 'email')


# 🧍 Patient Admin
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'age', 'gender')
    search_fields = ('user__username',)
    list_filter = ('gender',)


# 👨‍⚕️ Doctor Admin
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'specialization', 'experience')
    search_fields = ('user__username', 'specialization')


# 📅 Appointment Admin
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'date', 'time', 'status')
    list_filter = ('status', 'date')
    search_fields = ('patient__user__username', 'doctor__user__username')


# 💊 Prescription Admin
@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'appointment', 'doctor', 'created_at')
    search_fields = ('appointment__id',)


# 🧪 Lab Report Admin
@admin.register(LabReport)
class LabReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'report_name', 'uploaded_at')
    search_fields = ('patient__user__username',)


# 💰 Invoice Admin
@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'amount', 'created_at')
    search_fields = ('patient__user__username',)