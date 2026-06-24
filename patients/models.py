from django.db import models
from django.contrib.auth.models import User

class Patient(models.Model):
    GENDER = [('M','Male'),('F','Female'),('O','Other')]
    BLOOD  = [('A+','A+'),('A-','A-'),('B+','B+'),('B-','B-'),('AB+','AB+'),('AB-','AB-'),('O+','O+'),('O-','O-')]

    patient_id              = models.CharField(max_length=12, unique=True, editable=False)
    user                    = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)
    first_name              = models.CharField(max_length=60)
    last_name               = models.CharField(max_length=60)
    email                   = models.EmailField(unique=True)
    phone                   = models.CharField(max_length=15)
    gender                  = models.CharField(max_length=1, choices=GENDER)
    date_of_birth           = models.DateField()
    blood_group             = models.CharField(max_length=3, choices=BLOOD, blank=True)
    address                 = models.TextField()
    city                    = models.CharField(max_length=60)
    state                   = models.CharField(max_length=60)
    pincode                 = models.CharField(max_length=10, blank=True)
    emergency_contact_name  = models.CharField(max_length=100, blank=True)
    emergency_contact_phone = models.CharField(max_length=15, blank=True)
    allergies               = models.TextField(blank=True)
    medical_history         = models.TextField(blank=True)
    is_active               = models.BooleanField(default=True)
    registered_at           = models.DateTimeField(auto_now_add=True)
    updated_at              = models.DateTimeField(auto_now=True)

    class Meta: ordering = ['-registered_at']

    def save(self, *args, **kwargs):
        if not self.patient_id:
            last = Patient.objects.order_by('-id').first()
            n = (last.id + 1) if last else 1
            self.patient_id = f"PAT{n:05d}"
        super().save(*args, **kwargs)

    def __str__(self):       return f"{self.first_name} {self.last_name} ({self.patient_id})"
    @property
    def full_name(self):     return f"{self.first_name} {self.last_name}"
    @property
    def initials(self):      return f"{self.first_name[0]}{self.last_name[0]}"
    @property
    def age(self):
        from datetime import date
        t = date.today()
        return t.year - self.date_of_birth.year - ((t.month, t.day) < (self.date_of_birth.month, self.date_of_birth.day))
