from django.contrib import admin
from .models import LawyerProfile
@admin.register(LawyerProfile)
class LawyerProfileAdmin(admin.ModelAdmin):
    list_display = ('user','specialty','years_practice','is_fake')
