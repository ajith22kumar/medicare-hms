from django.urls import path
from . import views
app_name = 'appointments'
urlpatterns = [
    path('',                    views.apt_list,     name='list'),
    path('create/',             views.apt_create,   name='create'),
    path('today/',              views.today_queue,  name='today'),
    path('<int:pk>/',           views.apt_detail,   name='detail'),
    path('<int:pk>/edit/',      views.apt_update,   name='update'),
    path('<int:pk>/cancel/',    views.apt_cancel,   name='cancel'),
    path('<int:pk>/complete/',  views.apt_complete, name='complete'),
    path('<int:pk>/confirm/',   views.apt_confirm,  name='confirm'),
]
