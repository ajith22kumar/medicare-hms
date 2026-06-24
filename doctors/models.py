from django.db import models

class Department(models.Model):
    name        = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon        = models.CharField(max_length=50, default='fa-hospital')
    color       = models.CharField(max_length=20, default='#0ea5e9')
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta: ordering = ['name']
    def __str__(self): return self.name

class Doctor(models.Model):
    GENDER   = [('M','Male'),('F','Female'),('O','Other')]
    STATUS   = [('active','Active'),('inactive','Inactive'),('on_leave','On Leave')]

    first_name       = models.CharField(max_length=60)
    last_name        = models.CharField(max_length=60)
    email            = models.EmailField(unique=True)
    phone            = models.CharField(max_length=15)
    gender           = models.CharField(max_length=1, choices=GENDER)
    date_of_birth    = models.DateField(null=True, blank=True)
    department       = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='doctors')
    specialization   = models.CharField(max_length=120)
    qualification    = models.CharField(max_length=200)
    experience_years = models.PositiveIntegerField(default=0)
    license_number   = models.CharField(max_length=60, unique=True)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status           = models.CharField(max_length=10, choices=STATUS, default='active')
    bio              = models.TextField(blank=True)
    photo            = models.ImageField(upload_to='doctors/', null=True, blank=True)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    class Meta: ordering = ['first_name','last_name']

    def __str__(self):      return f"Dr. {self.first_name} {self.last_name}"
    @property
    def full_name(self):    return f"Dr. {self.first_name} {self.last_name}"
    @property
    def initials(self):     return f"{self.first_name[0]}{self.last_name[0]}"

class DoctorSchedule(models.Model):
    DAYS = [(0,'Monday'),(1,'Tuesday'),(2,'Wednesday'),(3,'Thursday'),(4,'Friday'),(5,'Saturday'),(6,'Sunday')]
    doctor          = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='schedules')
    day_of_week     = models.IntegerField(choices=DAYS)
    start_time      = models.TimeField()
    end_time        = models.TimeField()
    max_appointments= models.PositiveIntegerField(default=12)
    is_available    = models.BooleanField(default=True)

    class Meta: unique_together=['doctor','day_of_week']; ordering=['day_of_week']
    def __str__(self): return f"{self.doctor} — {self.get_day_of_week_display()}"
