# Federico Sánchez Vidarte
# Variables y tipos de datos

# Crea tres variables y muestra su valor usando print()
var_string = "Hola"
var_int = 42
var_bool = True

print(f"Variable de tipo string: {var_string} (Tipo: {type(var_string)})")
print(f"Variable de tipo int: {var_int} (Tipo: {type(var_int)})")
print(f"Variable de tipo bool: {var_bool} (Tipo: {type(var_bool)})")

# Usa input() para pedir el nombre del usuario y muestra un saludo por pantalla
nombre = input("Ingresa tu nombre: ")
print(f"{var_string}, {nombre}")