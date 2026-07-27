from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    address = models.TextField()
    disease = models.CharField(max_length=100)
    admission_date = models.DateField()

    def __str__(self):
        return self.name
    