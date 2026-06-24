from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from datetime import date
from .models import Appointment, MedicalRecord
from .serializers import AppointmentSerializer, MedicalRecordSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset        = Appointment.objects.select_related('patient','doctor').all()
    serializer_class= AppointmentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields= ['status','appointment_date','doctor','patient','apt_type','priority']
    search_fields   = ['patient__first_name','patient__last_name','appointment_id']
    ordering_fields = ['appointment_date','appointment_time','created_at']

    @action(detail=False)
    def today(self, request):
        qs = self.queryset.filter(appointment_date=date.today())
        return Response(self.get_serializer(qs, many=True).data)

    @action(detail=True, methods=['post'])
    def change_status(self, request, pk=None):
        apt = self.get_object()
        st  = request.data.get('status')
        if st in dict(Appointment.STATUS):
            apt.status = st; apt.save()
            return Response({'status': st})
        return Response({'error': 'invalid status'}, status=400)

class MedicalRecordViewSet(viewsets.ReadOnlyModelViewSet):
    queryset        = MedicalRecord.objects.select_related('patient','doctor').all()
    serializer_class= MedicalRecordSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields= ['patient','doctor','visit_date']
