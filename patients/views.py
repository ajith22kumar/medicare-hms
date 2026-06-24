from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Patient
from .forms import PatientForm

@login_required
def patient_list(request):
    qs = Patient.objects.filter(is_active=True)
    q  = request.GET.get('q','')
    bg = request.GET.get('bg','')
    g  = request.GET.get('gender','')
    if q:  qs = qs.filter(Q(first_name__icontains=q)|Q(last_name__icontains=q)|Q(email__icontains=q)|Q(phone__icontains=q)|Q(patient_id__icontains=q))
    if bg: qs = qs.filter(blood_group=bg)
    if g:  qs = qs.filter(gender=g)
    return render(request,'patients/list.html',{'patients':qs,'q':q,'bg':bg,'gender':g,'blood_choices':Patient.BLOOD,'gender_choices':Patient.GENDER})

@login_required
def patient_detail(request, pk):
    pat   = get_object_or_404(Patient, pk=pk)
    appts = pat.appointments.select_related('doctor').order_by('-appointment_date')
    recs  = pat.medical_records.select_related('doctor').order_by('-visit_date')
    stats = {
        'total':     appts.count(),
        'completed': appts.filter(status='completed').count(),
        'pending':   appts.filter(status__in=['pending','confirmed']).count(),
    }
    return render(request,'patients/detail.html',{'patient':pat,'appts':appts[:10],'records':recs[:6],'stats':stats})

@login_required
def patient_create(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        p = form.save()
        messages.success(request, f'Patient {p.full_name} registered — ID: {p.patient_id}')
        return redirect('patients:detail', pk=p.pk)
    return render(request,'patients/form.html',{'form':form,'title':'Register Patient'})

@login_required
def patient_update(request, pk):
    pat  = get_object_or_404(Patient, pk=pk)
    form = PatientForm(request.POST or None, instance=pat)
    if form.is_valid():
        form.save()
        messages.success(request, 'Patient updated.')
        return redirect('patients:detail', pk=pk)
    return render(request,'patients/form.html',{'form':form,'title':'Edit Patient','patient':pat})

@login_required
def patient_delete(request, pk):
    pat = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        pat.is_active = False
        pat.save()
        messages.warning(request, f'{pat.full_name} deactivated.')
        return redirect('patients:list')
    return render(request,'patients/confirm_delete.html',{'patient':pat})
