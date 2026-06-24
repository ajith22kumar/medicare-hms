from django.urls import path
from . import views
app_name = 'doctors'
urlpatterns = [
    path('',                      views.doctor_list,    name='list'),
    path('create/',               views.doctor_create,  name='create'),
    path('<int:pk>/',             views.doctor_detail,  name='detail'),
    path('<int:pk>/edit/',        views.doctor_update,  name='update'),
    path('<int:pk>/delete/',      views.doctor_delete,  name='delete'),
    path('<int:pk>/schedule/',    views.schedule_manage,name='schedule'),
    path('departments/',          views.dept_list,      name='dept_list'),
    path('departments/create/',   views.dept_create,    name='dept_create'),
    path('departments/<int:pk>/edit/', views.dept_update, name='dept_update'),
]
