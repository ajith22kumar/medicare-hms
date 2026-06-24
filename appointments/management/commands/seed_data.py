from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from doctors.models import Doctor, Department, DoctorSchedule
from patients.models import Patient
from appointments.models import Appointment
from datetime import date, time, timedelta
import random

class Command(BaseCommand):
    help = 'Seed database with realistic sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.MIGRATE_HEADING('🏥 Seeding MediCare HMS...'))

        # Admin
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@medicare.com', 'admin123')
            self.stdout.write('  ✓ Admin user created (admin / admin123)')

        # Departments
        depts_data = [
            ('Cardiology',     'Heart & cardiovascular care',          'fa-heart',         '#ef4444'),
            ('Neurology',      'Brain & nervous system',               'fa-brain',         '#8b5cf6'),
            ('Orthopedics',    'Bone, joint & musculoskeletal',        'fa-bone',          '#f59e0b'),
            ('Pediatrics',     'Child & adolescent healthcare',        'fa-baby',          '#10b981'),
            ('Gynecology',     'Women\'s reproductive health',         'fa-venus',         '#ec4899'),
            ('General Medicine','Primary care & general health',       'fa-stethoscope',   '#3b82f6'),
            ('Dermatology',    'Skin diseases & aesthetics',           'fa-hand-sparkles', '#f97316'),
            ('ENT',            'Ear, Nose & Throat',                   'fa-ear',           '#14b8a6'),
            ('Ophthalmology',  'Eye care & vision',                    'fa-eye',           '#6366f1'),
            ('Psychiatry',     'Mental health & wellness',             'fa-brain',         '#a78bfa'),
        ]
        departments = {}
        for name, desc, icon, color in depts_data:
            d, _ = Department.objects.get_or_create(name=name, defaults={'description': desc, 'icon': icon, 'color': color})
            departments[name] = d
        self.stdout.write(f'  ✓ {len(departments)} departments ready')

        # Doctors
        doctors_raw = [
            ('Rajesh',    'Kumar',   'rajesh.kumar@mc.com',    '9876543201', 'M', 'Cardiology',    'Senior Cardiologist',  'MD, DM Cardiology',    16, 'MC-LIC-001', 800),
            ('Priya',     'Sharma',  'priya.sharma@mc.com',    '9876543202', 'F', 'Neurology',     'Consultant Neurologist','MD, DM Neurology',     13, 'MC-LIC-002', 900),
            ('Anand',     'Patel',   'anand.patel@mc.com',     '9876543203', 'M', 'Orthopedics',   'Orthopedic Surgeon',   'MS Orthopedics',       19, 'MC-LIC-003', 700),
            ('Deepa',     'Nair',    'deepa.nair@mc.com',      '9876543204', 'F', 'Pediatrics',    'Pediatrician',         'MD Pediatrics',        11, 'MC-LIC-004', 600),
            ('Suresh',    'Menon',   'suresh.menon@mc.com',    '9876543205', 'M', 'General Medicine','General Physician',  'MBBS, MD',              9, 'MC-LIC-005', 500),
            ('Kavitha',   'Reddy',   'kavitha.reddy@mc.com',   '9876543206', 'F', 'Gynecology',    'Gynecologist',         'MD, DGO',              15, 'MC-LIC-006', 750),
            ('Mohammed',  'Ali',     'mohammed.ali@mc.com',    '9876543207', 'M', 'Dermatology',   'Dermatologist',        'MD Dermatology',       10, 'MC-LIC-007', 650),
            ('Lakshmi',   'Iyer',    'lakshmi.iyer@mc.com',    '9876543208', 'F', 'ENT',           'ENT Specialist',       'MS ENT',               12, 'MC-LIC-008', 600),
            ('Vikram',    'Singh',   'vikram.singh@mc.com',    '9876543209', 'M', 'Ophthalmology', 'Ophthalmologist',      'MS Ophthalmology',      8, 'MC-LIC-009', 700),
            ('Anitha',    'Pillai',  'anitha.pillai@mc.com',   '9876543210', 'F', 'Psychiatry',    'Psychiatrist',         'MD Psychiatry',        14, 'MC-LIC-010', 850),
        ]
        doctors = []
        for fn, ln, em, ph, g, dept, spec, qual, exp, lic, fee in doctors_raw:
            doc, created = Doctor.objects.get_or_create(license_number=lic, defaults={
                'first_name': fn, 'last_name': ln, 'email': em, 'phone': ph, 'gender': g,
                'department': departments[dept], 'specialization': spec, 'qualification': qual,
                'experience_years': exp, 'consultation_fee': fee, 'status': 'active',
                'bio': f'{fn} {ln} is a highly qualified {spec} with {exp} years of experience.'
            })
            doctors.append(doc)
            if created:
                for day in range(5):
                    DoctorSchedule.objects.get_or_create(doctor=doc, day_of_week=day, defaults={
                        'start_time': time(9, 0), 'end_time': time(17, 0), 'max_appointments': 15
                    })
        self.stdout.write(f'  ✓ {len(doctors)} doctors ready')

        # Patients
        patients_raw = [
            ('Arun',      'Krishnan',  'arun.k@email.com',     '9500001001', 'M', date(1985, 3, 15), 'B+',  'Chennai',    '12, Gandhi Nagar'),
            ('Meena',     'Sundaram',  'meena.s@email.com',    '9500001002', 'F', date(1992, 7, 22), 'O+',  'Chennai',    '45, Anna Salai'),
            ('Vijay',     'Rajan',     'vijay.r@email.com',    '9500001003', 'M', date(1978, 11, 5), 'A+',  'Coimbatore', '78, RS Puram'),
            ('Santha',    'Devi',      'santha.d@email.com',   '9500001004', 'F', date(1965, 4, 30), 'AB+', 'Madurai',    '22, Usman Road'),
            ('Karthik',   'Balu',      'karthik.b@email.com',  '9500001005', 'M', date(1990, 9, 18), 'O-',  'Salem',      '55, Omalur Road'),
            ('Radha',     'Mohan',     'radha.m@email.com',    '9500001006', 'F', date(1988, 1, 12), 'B-',  'Chennai',    '9, Luz Church Road'),
            ('Senthil',   'Nathan',    'senthil.n@email.com',  '9500001007', 'M', date(1975, 6, 25), 'A-',  'Trichy',     '33, Teppakulam'),
            ('Geetha',    'Ravi',      'geetha.r@email.com',   '9500001008', 'F', date(1995, 12, 8), 'O+',  'Chennai',    '67, Mylapore'),
            ('Bala',      'Murali',    'bala.m@email.com',     '9500001009', 'M', date(2005, 2, 14), 'AB-', 'Vellore',    '14, VIT Road'),
            ('Anitha',    'Selvam',    'anitha.sel@email.com', '9500001010', 'F', date(1970, 8, 19), 'B+',  'Chennai',    '88, T Nagar'),
            ('Ramu',      'Natarajan', 'ramu.n@email.com',     '9500001011', 'M', date(1983, 5, 7),  'A+',  'Chennai',    '101, Adyar'),
            ('Preethi',   'Kumar',     'preethi.k@email.com',  '9500001012', 'F', date(2000, 10, 22),'O+',  'Coimbatore', '23, Gandhipuram'),
        ]
        patients = []
        for fn, ln, em, ph, g, dob, bg, city, addr in patients_raw:
            p, _ = Patient.objects.get_or_create(email=em, defaults={
                'first_name': fn, 'last_name': ln, 'phone': ph, 'gender': g,
                'date_of_birth': dob, 'blood_group': bg, 'address': addr,
                'city': city, 'state': 'Tamil Nadu', 'pincode': '600001'
            })
            patients.append(p)
        self.stdout.write(f'  ✓ {len(patients)} patients ready')

        # Appointments
        today   = date.today()
        statuses = ['completed','completed','completed','confirmed','pending','cancelled','no_show']
        types    = ['consultation','follow_up','routine','emergency','lab']
        priorities = ['normal','normal','normal','high','low','urgent']
        times    = [time(h, m) for h in range(9, 17) for m in (0, 30)]
        count = 0
        for i in range(60):
            d    = today - timedelta(days=i)
            n    = random.randint(3, 8)
            for _ in range(n):
                pat = random.choice(patients)
                doc = random.choice(doctors)
                st  = random.choice(statuses)
                if i == 0: st = random.choice(['pending','confirmed','pending'])
                if i < 0:  st = random.choice(['pending','confirmed'])
                Appointment.objects.create(
                    patient=pat, doctor=doc,
                    appointment_date=d,
                    appointment_time=random.choice(times),
                    apt_type=random.choice(types),
                    priority=random.choice(priorities),
                    status=st,
                    symptoms='Patient reported general discomfort and fatigue.',
                    fee_amount=doc.consultation_fee,
                    fee_paid=(st == 'completed'),
                )
                count += 1

        self.stdout.write(f'  ✓ {count} appointments created')
        self.stdout.write(self.style.SUCCESS('\n✅ Seeding complete!'))
        self.stdout.write('   Run: python manage.py runserver')
        self.stdout.write('   Login: admin / admin123\n')
