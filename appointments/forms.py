from django import forms
from .models import Appointment, MedicalRecord
from patients.models import Patient
from doctors.models import Doctor

class AppointmentForm(forms.ModelForm):
    class Meta:
        model  = Appointment
        fields = ['patient','doctor','appointment_date','appointment_time',
                  'apt_type','priority','symptoms','notes','fee_amount','fee_paid']
        widgets = {
            'patient':          forms.Select(attrs={'class':'form-select hms-input'}),
            'doctor':           forms.Select(attrs={'class':'form-select hms-input'}),
            'appointment_date': forms.DateInput(attrs={'class':'form-control hms-input','type':'date'}),
            'appointment_time': forms.TimeInput(attrs={'class':'form-control hms-input','type':'time'}),
            'apt_type':         forms.Select(attrs={'class':'form-select hms-input'}),
            'priority':         forms.Select(attrs={'class':'form-select hms-input'}),
            'symptoms':         forms.Textarea(attrs={'class':'form-control hms-input','rows':3}),
            'notes':            forms.Textarea(attrs={'class':'form-control hms-input','rows':2}),
            'fee_amount':       forms.NumberInput(attrs={'class':'form-control hms-input'}),
            'fee_paid':         forms.CheckboxInput(attrs={'class':'form-check-input'}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['patient'].queryset = Patient.objects.filter(is_active=True).order_by('first_name')
        self.fields['doctor'].queryset  = Doctor.objects.filter(status='active').order_by('first_name')

class MedicalRecordForm(forms.ModelForm):
    class Meta:
        model  = MedicalRecord
        fields = ['chief_complaint','diagnosis','treatment_plan','medications',
                  'lab_results','follow_up_date','follow_up_notes']
        widgets = {
            'chief_complaint': forms.Textarea(attrs={'class':'form-control hms-input','rows':2}),
            'diagnosis':       forms.Textarea(attrs={'class':'form-control hms-input','rows':3}),
            'treatment_plan':  forms.Textarea(attrs={'class':'form-control hms-input','rows':3}),
            'medications':     forms.Textarea(attrs={'class':'form-control hms-input','rows':3}),
            'lab_results':     forms.Textarea(attrs={'class':'form-control hms-input','rows':2}),
            'follow_up_date':  forms.DateInput(attrs={'class':'form-control hms-input','type':'date'}),
            'follow_up_notes': forms.Textarea(attrs={'class':'form-control hms-input','rows':2}),
        }
