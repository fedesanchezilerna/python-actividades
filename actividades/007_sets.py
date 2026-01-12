# 5 ejemplos de uso de sets en Python (métodos simplificados)

# Ejemplo 1: Crear un set y agregar elementos
mi_set = {1, 2, 3}
print("Ejemplo 1 - Set creado:", mi_set)

# Ejemplo 2: Eliminar elementos de un set
mi_set.discard(2888)  # discard no genera error si el elemento no existe
print("Ejemplo 2 - Set después de eliminar 2:", mi_set)

# Ejemplo 3: Operaciones de conjuntos (con operadores)
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print("Ejemplo 3 - Unión:", set_a | set_b)
print("Ejemplo 3 - Intersección:", set_a & set_b)
print("Ejemplo 3 - Diferencia:", set_a - set_b)

# Ejemplo 4: Verificar pertenencia
print("Ejemplo 4 - 1 está en set_a?:", 1 in set_a)
print("Ejemplo 4 - 7 está en set_a?:", 7 in set_a)

# Ejemplo 5: Iterar sobre un set
set_numeros = {10, 20, 30, 40}
print("Ejemplo 5 - Elementos del set:")
for numero in set_numeros:
    print(numero)