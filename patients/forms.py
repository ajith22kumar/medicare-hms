from django import forms
from .models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model  = Patient
        fields = ['first_name','last_name','email','phone','gender','date_of_birth',
                  'blood_group','address','city','state','pincode',
                  'emergency_contact_name','emergency_contact_phone','allergies','medical_history']
        widgets = {
            'first_name':              forms.TextInput(attrs={'class':'form-control hms-input'}),
            'last_name':               forms.TextInput(attrs={'class':'form-control hms-input'}),
            'email':                   forms.EmailInput(attrs={'class':'form-control hms-input'}),
            'phone':                   forms.TextInput(attrs={'class':'form-control hms-input'}),
            'gender':                  forms.Select(attrs={'class':'form-select hms-input'}),
            'date_of_birth':           forms.DateInput(attrs={'class':'form-control hms-input','type':'date'}),
            'blood_group':             forms.Select(attrs={'class':'form-select hms-input'}),
            'address':                 forms.Textarea(attrs={'class':'form-control hms-input','rows':2}),
            'city':                    forms.TextInput(attrs={'class':'form-control hms-input'}),
            'state':                   forms.TextInput(attrs={'class':'form-control hms-input'}),
            'pincode':                 forms.TextInput(attrs={'class':'form-control hms-input'}),
            'emergency_contact_name':  forms.TextInput(attrs={'class':'form-control hms-input'}),
            'emergency_contact_phone': forms.TextInput(attrs={'class':'form-control hms-input'}),
            'allergies':               forms.Textarea(attrs={'class':'form-control hms-input','rows':2}),
            'medical_history':         forms.Textarea(attrs={'class':'form-control hms-input','rows':3}),
        }
