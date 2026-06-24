from django.db import models
from patients.models import Patient
from doctors.models import Doctor

class Appointment(models.Model):
    STATUS   = [('pending','Pending'),('confirmed','Confirmed'),('completed','Completed'),('cancelled','Cancelled'),('no_show','No Show')]
    TYPE     = [('consultation','Consultation'),('follow_up','Follow Up'),('emergency','Emergency'),('routine','Routine Checkup'),('lab','Lab Test')]
    PRIORITY = [('low','Low'),('normal','Normal'),('high','High'),('urgent','Urgent')]

    appointment_id   = models.CharField(max_length=12, unique=True, editable=False)
    patient          = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor           = models.ForeignKey(Doctor,  on_delete=models.CASCADE, related_name='appointments')
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    apt_type         = models.CharField(max_length=15, choices=TYPE,     default='consultation')
    priority         = models.CharField(max_length=10, choices=PRIORITY, default='normal')
    status           = models.CharField(max_length=12, choices=STATUS,   default='pending')
    symptoms         = models.TextField(blank=True)
    notes            = models.TextField(blank=True)
    diagnosis        = models.TextField(blank=True)
    prescription     = models.TextField(blank=True)
    fee_amount       = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    fee_paid         = models.BooleanField(default=False)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    class Meta: ordering = ['-appointment_date','-appointment_time']

    def save(self, *args, **kwargs):
        if not self.appointment_id:
            last = Appointment.objects.order_by('-id').first()
            n = (last.id + 1) if last else 1
            self.appointment_id = f"APT{n:06d}"
        if not self.fee_amount and self.doctor_id:
            self.fee_amount = self.doctor.consultation_fee
        super().save(*args, **kwargs)

    def __str__(self): return f"{self.appointment_id} | {self.patient} → {self.doctor}"

class MedicalRecord(models.Model):
    appointment    = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='medical_record')
    patient        = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_records')
    doctor         = models.ForeignKey(Doctor,  on_delete=models.CASCADE, related_name='medical_records')
    visit_date     = models.DateField()
    chief_complaint= models.TextField()
    diagnosis      = models.TextField()
    treatment_plan = models.TextField()
    medications    = models.TextField(blank=True)
    lab_results    = models.TextField(blank=True)
    follow_up_date = models.DateField(null=True, blank=True)
    follow_up_notes= models.TextField(blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta: ordering = ['-visit_date']
    def __str__(self): return f"Record — {self.patient} on {self.visit_date}"
