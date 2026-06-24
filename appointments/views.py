from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from datetime import date
from .models import Appointment, MedicalRecord
from patients.models import Patient
from doctors.models import Doctor
from .forms import AppointmentForm, MedicalRecordForm

@login_required
def apt_list(request):
    qs = Appointment.objects.select_related('patient','doctor')
    q   = request.GET.get('q','')
    st  = request.GET.get('status','')
    dt  = request.GET.get('date','')
    doc = request.GET.get('doctor','')
    tp  = request.GET.get('type','')
    if q:   qs = qs.filter(Q(patient__first_name__icontains=q)|Q(patient__last_name__icontains=q)|Q(appointment_id__icontains=q)|Q(doctor__first_name__icontains=q))
    if st:  qs = qs.filter(status=st)
    if dt:  qs = qs.filter(appointment_date=dt)
    if doc: qs = qs.filter(doctor_id=doc)
    if tp:  qs = qs.filter(apt_type=tp)
    return render(request,'appointments/list.html',{
        'appointments':qs,'q':q,'selected_status':st,'selected_date':dt,
        'selected_doctor':doc,'selected_type':tp,
        'doctors':Doctor.objects.filter(status='active'),
        'status_choices':Appointment.STATUS,'type_choices':Appointment.TYPE,
    })

@login_required
def apt_detail(request, pk):
    apt = get_object_or_404(Appointment, pk=pk)
    rec = getattr(apt,'medical_record',None)
    return render(request,'appointments/detail.html',{'apt':apt,'record':rec})

@login_required
def apt_create(request):
    initial = {}
    pid = request.GET.get('patient')
    if pid:
        try: initial['patient'] = Patient.objects.get(pk=pid)
        except: pass
    form = AppointmentForm(request.POST or None, initial=initial)
    if form.is_valid():
        apt = form.save()
        messages.success(request, f'Appointment {apt.appointment_id} booked.')
        return redirect('appointments:detail', pk=apt.pk)
    return render(request,'appointments/form.html',{'form':form,'title':'Book Appointment'})

@login_required
def apt_update(request, pk):
    apt  = get_object_or_404(Appointment, pk=pk)
    form = AppointmentForm(request.POST or None, instance=apt)
    if form.is_valid():
        form.save()
        messages.success(request, 'Appointment updated.')
        return redirect('appointments:detail', pk=pk)
    return render(request,'appointments/form.html',{'form':form,'title':'Edit Appointment','apt':apt})

@login_required
def apt_cancel(request, pk):
    apt = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        apt.status = 'cancelled'
        apt.save()
        messages.warning(request, f'{apt.appointment_id} cancelled.')
        return redirect('appointments:list')
    return render(request,'appointments/cancel.html',{'apt':apt})

@login_required
def apt_complete(request, pk):
    apt = get_object_or_404(Appointment, pk=pk)
    form = MedicalRecordForm(request.POST or None, initial={'chief_complaint':apt.symptoms})
    if request.method == 'POST' and form.is_valid():
        apt.status      = 'completed'
        apt.diagnosis   = form.cleaned_data.get('diagnosis','')
        apt.prescription= form.cleaned_data.get('medications','')
        apt.save()
        rec = form.save(commit=False)
        rec.appointment = apt
        rec.patient     = apt.patient
        rec.doctor      = apt.doctor
        rec.visit_date  = apt.appointment_date
        rec.save()
        messages.success(request, 'Appointment completed and medical record saved.')
        return redirect('appointments:detail', pk=pk)
    return render(request,'appointments/complete.html',{'form':form,'apt':apt})

@login_required
def apt_confirm(request, pk):
    apt = get_object_or_404(Appointment, pk=pk)
    apt.status = 'confirmed'
    apt.save()
    messages.success(request, f'{apt.appointment_id} confirmed.')
    return redirect('appointments:detail', pk=pk)

@login_required
def today_queue(request):
    today = date.today()
    apts  = Appointment.objects.filter(appointment_date=today).select_related('patient','doctor').order_by('appointment_time')
    return render(request,'appointments/today.html',{'apts':apts,'today':today})
