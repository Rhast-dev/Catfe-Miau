from django.db import models

# Create your models here.
class Usuario(models.Model):

    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    activo = models.BooleanField(default=True)
    telefono = models.CharField(max_length=20)
    genero = models.CharField(max_length=10, default='Otro')

    class Meta:
        abstract = True

class Empleado(Usuario):
    documento = models.CharField(max_length=20, unique=True)
    tipo_documento = models.CharField(max_length=20)
    cargo = models.CharField(max_length=50)
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    seguro_social = models.CharField(max_length=20, default='EPS SURA')
    fondo_pensiones = models.CharField(max_length=20, default='COLPENSIONES')
    direccion = models.CharField(max_length=200)

    class Meta:
        db_table = 'empleados'
    
class Cliente(Usuario):

    class Meta:
        db_table = 'clientes'
