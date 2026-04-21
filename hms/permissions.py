from rest_framework.permissions import BasePermission

from rest_framework.permissions import BasePermission


#  ADMIN PERMISSION
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'


#  DOCTOR PERMISSION
class IsDoctor(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'doctor'


#  PATIENT PERMISSION
class IsPatient(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'patient'


#  RECEPTIONIST PERMISSION
class IsReceptionist(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'receptionist'


#  COMBINED PERMISSION (Doctor OR Admin)
class IsDoctorOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['doctor', 'admin']


#  PATIENT OR ADMIN
class IsPatientOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['patient', 'admin']