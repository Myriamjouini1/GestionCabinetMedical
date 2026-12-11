from django.urls import path,include
from . import views


urlpatterns = [
    path('home/<classe>/', views.home, name='AccountApp_home'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctorLV/', views.DoctorListView.as_view(), name='doctor_LV'),
    path('doctor/<int:doctor_id>/', views.doctorDetail, name='doctor_detail')
]