from django.db import models
from django.contrib.auth.models import User
class LawyerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialty = models.CharField(max_length=120, blank=True)
    years_practice = models.PositiveIntegerField(null=True, blank=True)
    is_fake = models.BooleanField(default=False)
    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} - {self.specialty}"
