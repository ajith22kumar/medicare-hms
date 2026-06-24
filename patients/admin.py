from django.contrib import admin
from .models import Patient
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display  = ['patient_id','full_name','phone','blood_group','city','is_active']
    list_filter   = ['gender','blood_group','is_active']
    search_fields = ['first_name','last_name','email','patient_id']
    readonly_fields=['patient_id']
