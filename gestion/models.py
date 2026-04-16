from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    edad = models.IntegerField()

    def __str__(self):
        return self.nombre

class Cuenta(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='cuentas')
    numero_cuenta = models.CharField(max_length=20, unique=True)
    saldo = models.DecimalField(max_digits=15, decimal_places=2)

    def __str__(self):
        return f"Cuenta {self.numero_cuenta} - {self.cliente.nombre}"

class Transaccion(models.Model):
    TIPOS_TRANSACCION = [
        ('deposito', 'Depósito'),
        ('retiro', 'Retiro'),
    ]

    cuenta = models.ForeignKey(Cuenta, on_delete=models.CASCADE, related_name='transacciones')
    monto = models.DecimalField(max_digits=15, decimal_places=2)
    tipo = models.CharField(max_length=10, choices=TIPOS_TRANSACCION)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo.capitalize()} de {self.monto} - {self.cuenta.numero_cuenta}"