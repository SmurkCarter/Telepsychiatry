from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ("student", "Student"),
        ("clinician", "Clinician"),
        ("admin", "Admin"),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")

    # Optional extra fields
    phone = models.CharField(max_length=20, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
