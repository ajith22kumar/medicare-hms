# MediCare HMS — Full Hospital Appointment Booking & Analysis System

Django + MySQL + Bootstrap 5 + Chart.js

## Quick Start

### 1. MySQL setup
```sql
CREATE DATABASE medicare_hms CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Configure DB in `core/settings.py`
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'medicare_hms',
        'USER': 'root',
        'PASSWORD': '12345',   # ← change this
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3. Install & run
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

### 4. Login
URL: http://127.0.0.1:8000
Credentials: **admin / admin123**

---

## Features
- Dashboard with live stats, charts, today's queue, top doctors
- Appointment booking, confirmation, completion with medical records, cancellation
- Patient registration, profiles, history, records
- Doctor CRUD, department management, weekly schedules
- REST API with filtering, search, ordering
- Analytics reports: daily trends, revenue, type/priority breakdown

## URL Map
| URL | Page |
|-----|------|
| `/dashboard/` | Analytics Dashboard |
| `/dashboard/reports/` | Reports & Charts |
| `/appointments/` | Appointments |
| `/appointments/today/` | Today's Queue |
| `/appointments/create/` | Book Appointment |
| `/patients/` | Patient List |
| `/patients/create/` | Register Patient |
| `/doctors/` | Doctor List |
| `/doctors/departments/` | Departments |
| `/api/appointments/` | REST API |
| `/admin/` | Django Admin |

## REST API
```
GET  /api/appointments/                     # list
POST /api/appointments/                     # create
GET  /api/appointments/{id}/               # detail
PUT  /api/appointments/{id}/               # update
GET  /api/appointments/today/              # today's
POST /api/appointments/{id}/change_status/ # update status

GET  /api/medical-records/                 # records list
```
Filters: `?status=completed&doctor=1&apt_type=consultation`
Search:  `?search=patient_name`
