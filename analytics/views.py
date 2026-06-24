from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, Q
from django.db.models.functions import TruncDate
from datetime import date, timedelta
import json

@login_required
def dashboard(request):
    from appointments.models import Appointment
    from patients.models import Patient
    from doctors.models import Doctor, Department

    today = date.today()
    m0    = today.replace(day=1)

    stats = {
        'patients':       Patient.objects.filter(is_active=True).count(),
        'doctors':        Doctor.objects.filter(status='active').count(),
        'today':          Appointment.objects.filter(appointment_date=today).count(),
        'month':          Appointment.objects.filter(appointment_date__gte=m0).count(),
        'pending':        Appointment.objects.filter(status='pending').count(),
        'completed_today':Appointment.objects.filter(appointment_date=today, status='completed').count(),
        'revenue_today':  Appointment.objects.filter(appointment_date=today, fee_paid=True).aggregate(t=Sum('fee_amount'))['t'] or 0,
        'revenue_month':  Appointment.objects.filter(appointment_date__gte=m0, fee_paid=True).aggregate(t=Sum('fee_amount'))['t'] or 0,
        'departments':    Department.objects.count(),
    }

    # 7-day trend
    labels, counts = [], []
    for i in range(6,-1,-1):
        d = today - timedelta(days=i)
        labels.append(d.strftime('%d %b'))
        counts.append(Appointment.objects.filter(appointment_date=d).count())

    # status pie
    status_raw    = Appointment.objects.values('status').annotate(n=Count('id'))
    status_labels = [s['status'].replace('_',' ').title() for s in status_raw]
    status_counts = [s['n'] for s in status_raw]

    # dept bar
    dept_raw = Department.objects.annotate(n=Count('doctors__appointments')).values('name','n').order_by('-n')[:6]

    # today queue
    today_apts = Appointment.objects.filter(appointment_date=today).select_related('patient','doctor').order_by('appointment_time')[:10]

    # top doctors
    from doctors.models import Doctor
    top_docs = Doctor.objects.filter(status='active').annotate(
        n=Count('appointments'),
        done=Count('appointments', filter=Q(appointments__status='completed'))
    ).order_by('-n')[:6]

    # recent patients
    recent_patients = Patient.objects.filter(is_active=True).order_by('-registered_at')[:5]

    ctx = {
        'stats': stats,
        'today_apts': today_apts,
        'top_docs': top_docs,
        'recent_patients': recent_patients,
        'chart_labels':  json.dumps(labels),
        'chart_counts':  json.dumps(counts),
        'status_labels': json.dumps(status_labels),
        'status_counts': json.dumps(status_counts),
        'dept_data':     list(dept_raw),
    }
    return render(request, 'analytics/dashboard.html', ctx)

@login_required
def reports(request):
    from appointments.models import Appointment
    from patients.models import Patient

    today  = date.today()
    period = int(request.GET.get('period', 30))
    start  = today - timedelta(days=period)

    daily = (Appointment.objects
             .filter(appointment_date__gte=start)
             .annotate(day=TruncDate('appointment_date'))
             .values('day')
             .annotate(n=Count('id'), rev=Sum('fee_amount'))
             .order_by('day'))

    d_labels  = [str(d['day']) for d in daily]
    d_counts  = [d['n'] for d in daily]
    d_revenue = [float(d['rev'] or 0) for d in daily]

    type_data = (Appointment.objects.filter(appointment_date__gte=start)
                 .values('apt_type').annotate(n=Count('id')))
    prio_data = (Appointment.objects.filter(appointment_date__gte=start)
                 .values('priority').annotate(n=Count('id')))
    dept_rev  = []
    from doctors.models import Department
    for dept in Department.objects.all():
        rev = Appointment.objects.filter(
            doctor__department=dept, appointment_date__gte=start, fee_paid=True
        ).aggregate(t=Sum('fee_amount'))['t'] or 0
        if rev: dept_rev.append({'name': dept.name, 'rev': float(rev)})
    dept_rev.sort(key=lambda x: -x['rev'])

    weekly_patients = []
    for i in range(4,0,-1):
        ws = today - timedelta(weeks=i); we = today - timedelta(weeks=i-1)
        weekly_patients.append({'w': f'Week -{i}', 'n': Patient.objects.filter(registered_at__date__gte=ws, registered_at__date__lt=we).count()})

    ctx = {
        'period': period,
        'd_labels':   json.dumps(d_labels),
        'd_counts':   json.dumps(d_counts),
        'd_revenue':  json.dumps(d_revenue),
        'type_data':  list(type_data),
        'prio_data':  list(prio_data),
        'dept_rev':   dept_rev,
        'weekly_patients': weekly_patients,
    }
    return render(request, 'analytics/reports.html', ctx)

