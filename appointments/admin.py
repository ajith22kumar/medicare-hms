from django.contrib import admin
from .models import Appointment, MedicalRecord
@admin.register(Appointment)
class AptAdmin(admin.ModelAdmin):
    list_display  = ['appointment_id','patient','doctor','appointment_date','status','priority']
    list_filter   = ['status','apt_type','priority']
    search_fields = ['appointment_id','patient__first_name','patient__last_name']
    readonly_fields=['appointment_id']
@admin.register(MedicalRecord)
class RecAdmin(admin.ModelAdmin):
    list_display  = ['patient','doctor','visit_date']
    search_fields = ['patient__first_name','diagnosis']
