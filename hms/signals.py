from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Appointment, Invoice
from .services import generate_invoice


#  Appointment Create hone par Notification
@receiver(post_save, sender=Appointment)
def appointment_created(sender, instance, created, **kwargs):
    if created:
        print(f"New Appointment Created: {instance}")
        print(" Send SMS / Email to patient & doctor")


#  Invoice Create hone par PDF Generate
@receiver(post_save, sender=Invoice)
def invoice_created(sender, instance, created, **kwargs):
    if created:
        print(f"Invoice Created: {instance}")

        #  Call service
        generate_invoice(instance)