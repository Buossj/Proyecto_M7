from django.contrib import admin
from.models import Cliente, Cuenta, Transaccion

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id','nombre', 'email', 'edad')
    search_fields = ('nombre', 'email')
    list_filter = ('edad',)
    ordering = ('nombre',)


#admin.site.register(Cuenta)
@admin.register(Cuenta)
class CuentaAdmin(admin.ModelAdmin):
    list_display = ('id','cliente', 'numero_cuenta', 'saldo')
    search_fields = ('numero_cuenta','cliente__nombre','cliente__email')
    list_filter = ('saldo',)
    ordering = ('numero_cuenta',)


#admin.site.register(Transaccion, TransaccionAdmin)
@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    list_display = ('id','cuenta','monto','tipo','fecha')
    search_fields = ('cuenta__numero','tipo')
    list_filter =('tipo','fecha')
    ordering = ('-fecha',)

