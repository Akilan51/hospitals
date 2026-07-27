from django.urls import path
from .import views

urlpatterns = [
    path("",views.register_patient,name='register'),
    path("success/",views.success,name='success'),
    path("patients/",views.patient_list,name='patients'),
]
