from django.db import models
from apps.accounts.models import User

class Assessment(models.Model):
    TYPE_CHOICES = (("PHQ-9", "PHQ-9"), ("GAD-7", "GAD-7"))
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    score = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type} for {self.user} on {self.date}"
