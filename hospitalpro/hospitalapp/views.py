from django.shortcuts import render,redirect
from .forms import PatientForm
from .models import Patient

def register_patient(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = PatientForm()

    return render(request,'patient_form.html',{'form':form})

def success(request):
    return render(request,'success.html')

def patient_list(requset):
    patients = Patient.objects.all()
    return render(requset,'patient_list.html',{'patients':patients})

def clean_age(self):
    age = self.cleaned_data['age']
    
    if age <=0:
        raise forms.ValidationError(
            'Age must be greater than 0'
        )
    return age