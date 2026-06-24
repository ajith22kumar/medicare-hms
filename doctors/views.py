from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count, Avg
from .models import Doctor, Department, DoctorSchedule
from .forms import DoctorForm, DepartmentForm, DoctorScheduleForm

@login_required
def doctor_list(request):
    qs   = Doctor.objects.select_related('department')
    q    = request.GET.get('q','')
    dept = request.GET.get('dept','')
    st   = request.GET.get('status','')
    if q:    qs = qs.filter(Q(first_name__icontains=q)|Q(last_name__icontains=q)|Q(specialization__icontains=q)|Q(license_number__icontains=q))
    if dept: qs = qs.filter(department_id=dept)
    if st:   qs = qs.filter(status=st)
    return render(request,'doctors/list.html',{'doctors':qs,'departments':Department.objects.all(),'q':q,'dept':dept,'status':st})

@login_required
def doctor_detail(request, pk):
    doc   = get_object_or_404(Doctor, pk=pk)
    appts = doc.appointments.select_related('patient').order_by('-appointment_date')[:12]
    stats = {
        'total':     doc.appointments.count(),
        'completed': doc.appointments.filter(status='completed').count(),
        'pending':   doc.appointments.filter(status='pending').count(),
        'revenue':   doc.appointments.filter(fee_paid=True).aggregate(t=Avg('fee_amount'))['t'] or 0,
    }
    return render(request,'doctors/detail.html',{'doctor':doc,'schedules':doc.schedules.all(),'appts':appts,'stats':stats})

@login_required
def doctor_create(request):
    form = DoctorForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        doc = form.save()
        messages.success(request, f'{doc.full_name} added successfully.')
        return redirect('doctors:detail', pk=doc.pk)
    return render(request,'doctors/form.html',{'form':form,'title':'Add Doctor'})

@login_required
def doctor_update(request, pk):
    doc  = get_object_or_404(Doctor, pk=pk)
    form = DoctorForm(request.POST or None, request.FILES or None, instance=doc)
    if form.is_valid():
        form.save()
        messages.success(request, 'Doctor updated.')
        return redirect('doctors:detail', pk=pk)
    return render(request,'doctors/form.html',{'form':form,'title':'Edit Doctor','doctor':doc})

@login_required
def doctor_delete(request, pk):
    doc = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doc.delete()
        messages.success(request, 'Doctor removed.')
        return redirect('doctors:list')
    return render(request,'doctors/confirm_delete.html',{'doctor':doc})

@login_required
def schedule_manage(request, pk):
    doc = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        form = DoctorScheduleForm(request.POST)
        if form.is_valid():
            sched = form.save(commit=False)
            sched.doctor = doc
            sched.save()
            messages.success(request, 'Schedule saved.')
            return redirect('doctors:detail', pk=pk)
    else:
        form = DoctorScheduleForm()
    return render(request,'doctors/schedule.html',{'form':form,'doctor':doc,'schedules':doc.schedules.all()})

@login_required
def dept_list(request):
    depts = Department.objects.annotate(doc_count=Count('doctors'))
    return render(request,'doctors/dept_list.html',{'departments':depts})

@login_required
def dept_create(request):
    form = DepartmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Department created.')
        return redirect('doctors:dept_list')
    return render(request,'doctors/dept_form.html',{'form':form,'title':'Add Department'})

@login_required
def dept_update(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    form = DepartmentForm(request.POST or None, instance=dept)
    if form.is_valid():
        form.save()
        messages.success(request, 'Department updated.')
        return redirect('doctors:dept_list')
    return render(request,'doctors/dept_form.html',{'form':form,'title':'Edit Department','dept':dept})
