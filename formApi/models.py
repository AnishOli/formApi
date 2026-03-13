from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=200)
    age=models.IntegerField()
    password=models.CharField(max_length=200)
    gender=models.CharField(max_length=50)
    subject=models.CharField(max_length=50)
    
    class Meta:
        db_table='Student Information'
        managed= True
        verbose_name='Student data'
        verbose_name_plural='All Student'
        ordering = ['name']
        
    def __str__(self):
        return self.name