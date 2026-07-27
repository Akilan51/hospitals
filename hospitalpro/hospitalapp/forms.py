from django import forms
from . models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model=Patient
        fields = '__all__'
        widgets={
            'admission_date':forms.DateInput(
                attrs={'type':'date'}
            )
        }