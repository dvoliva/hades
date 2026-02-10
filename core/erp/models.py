from datetime import datetime
from django.db import models

# Create your models here.

class Type(models.Model):
    name = models.CharField(max_length=50, verbose_name='nombre')

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'type'
        verbose_name = 'tipo'
        verbose_name_plural = 'tipos'
        ordering = ['id']

class Caregory(models.Model):
    name = models.CharField(max_length=50, verbose_name='nombre')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'categoría'
        verbose_name_plural = 'categorías'
        ordering = ['id']

class Employee(models.Model):
    categ = models.ManyToManyField(Caregory, verbose_name='categoría') #relación de muchos a muchos, un empleado puede tener muchas categorías y una categoría puede tener muchos empleados
    type = models.ForeignKey(Type, on_delete=models.CASCADE, verbose_name='tipo', null=True, blank=True) #relación de uno a muchos, un tipo puede tener muchos empleados, pero un empleado solo puede tener un tipo
    name = models.CharField(max_length=150, verbose_name='nombre')
    dni = models.CharField(max_length=10, unique=True, verbose_name='dni')
    date_joined = models.DateField(default=datetime.now, verbose_name='fecha de ingreso')
    date_created = models.DateTimeField(auto_now=True, verbose_name='fecha de creación')
    date_updated = models.DateTimeField(auto_now_add=True, verbose_name='fecha de actualización')
    age = models.PositiveIntegerField(verbose_name='edad')
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='salario')
    _state = models.BooleanField(default=True, verbose_name='estado')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True, verbose_name='avatar')
    cvitae = models.ImageField(upload_to='cvitaes/', null=True, blank=True, verbose_name='currículum')


    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'employee'
        verbose_name = 'empleado'
        verbose_name_plural = 'empleados'
        ordering = ['id']
