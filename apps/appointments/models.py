from django.db import models
from apps.accounts.models import User

class Appointment(models.Model):
    student = models.ForeignKey(User, related_name="appointments_as_student", on_delete=models.CASCADE)
    clinician = models.ForeignKey(User, related_name="appointments_as_clinician", on_delete=models.CASCADE)
    date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=[("pending","Pending"),("confirmed","Confirmed"),("completed","Completed")], default="pending")

    def __str__(self):
        return f"Appointment: {self.student} with {self.clinician} on {self.date}"
