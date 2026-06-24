from django.contrib import admin
from .models import Doctor, Department, DoctorSchedule
@admin.register(Department)
class DeptAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
@admin.register(Doctor)
class DocAdmin(admin.ModelAdmin):
    list_display = ['full_name','department','specialization','status','consultation_fee']
    list_filter  = ['status','department','gender']
    search_fields= ['first_name','last_name','email','license_number']
@admin.register(DoctorSchedule)
class SchedAdmin(admin.ModelAdmin):
    list_display = ['doctor','day_of_week','start_time','end_time','is_available']
