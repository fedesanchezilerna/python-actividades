# EJEMPLO 1: Cuenta Bancaria Simple

class CuentaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo  # Privado
    
    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
    
    def obtener_saldo(self):
        return self.__saldo


# Uso
cuenta = CuentaBancaria(1000)
cuenta.depositar(500)
print(f"Saldo: ${cuenta.obtener_saldo()}")
# cuenta.__saldo = -100  # Error: no se puede acceder directamente
