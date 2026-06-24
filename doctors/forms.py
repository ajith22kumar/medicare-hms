from django import forms
from .models import Doctor, Department, DoctorSchedule

W = lambda t, **kw: {'class': f'form-control{"" if t != "select" else ""} hms-input', **kw}
S = lambda **kw:    {'class': 'form-select hms-input', **kw}

class DepartmentForm(forms.ModelForm):
    class Meta:
        model  = Department
        fields = ['name','description','icon','color']
        widgets = {
            'name':        forms.TextInput(attrs={'class':'form-control hms-input'}),
            'description': forms.Textarea(attrs={'class':'form-control hms-input','rows':3}),
            'icon':        forms.TextInput(attrs={'class':'form-control hms-input','placeholder':'fa-hospital'}),
            'color':       forms.TextInput(attrs={'class':'form-control hms-input','type':'color'}),
        }

class DoctorForm(forms.ModelForm):
    class Meta:
        model  = Doctor
        fields = ['first_name','last_name','email','phone','gender','date_of_birth',
                  'department','specialization','qualification','experience_years',
                  'license_number','consultation_fee','status','bio','photo']
        widgets = {
            'first_name':       forms.TextInput(attrs={'class':'form-control hms-input'}),
            'last_name':        forms.TextInput(attrs={'class':'form-control hms-input'}),
            'email':            forms.EmailInput(attrs={'class':'form-control hms-input'}),
            'phone':            forms.TextInput(attrs={'class':'form-control hms-input'}),
            'gender':           forms.Select(attrs={'class':'form-select hms-input'}),
            'date_of_birth':    forms.DateInput(attrs={'class':'form-control hms-input','type':'date'}),
            'department':       forms.Select(attrs={'class':'form-select hms-input'}),
            'specialization':   forms.TextInput(attrs={'class':'form-control hms-input'}),
            'qualification':    forms.TextInput(attrs={'class':'form-control hms-input'}),
            'experience_years': forms.NumberInput(attrs={'class':'form-control hms-input'}),
            'license_number':   forms.TextInput(attrs={'class':'form-control hms-input'}),
            'consultation_fee': forms.NumberInput(attrs={'class':'form-control hms-input'}),
            'status':           forms.Select(attrs={'class':'form-select hms-input'}),
            'bio':              forms.Textarea(attrs={'class':'form-control hms-input','rows':3}),
            'photo':            forms.FileInput(attrs={'class':'form-control hms-input'}),
        }

class DoctorScheduleForm(forms.ModelForm):
    class Meta:
        model  = DoctorSchedule
        fields = ['day_of_week','start_time','end_time','max_appointments','is_available']
        widgets = {
            'day_of_week':      forms.Select(attrs={'class':'form-select hms-input'}),
            'start_time':       forms.TimeInput(attrs={'class':'form-control hms-input','type':'time'}),
            'end_time':         forms.TimeInput(attrs={'class':'form-control hms-input','type':'time'}),
            'max_appointments': forms.NumberInput(attrs={'class':'form-control hms-input'}),
            'is_available':     forms.CheckboxInput(attrs={'class':'form-check-input'}),
        }
