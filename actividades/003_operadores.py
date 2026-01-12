# Actividad:
# 1. Escribe en Python cinco ejemplos diferentes usando el operador not.
# 2. En cada caso, combina not con comparaciones numéricas, de texto o valores
# booleanos.
# 3. Antes de ejecutar el programa, predice si el resultado será True o False.
# 4. Ejecuta tu código y verifica si tu predicción fue correcta.
# 5. Agrega un comentario al lado de cada línea explicando por qué el resultado es
# así.
#  Archivo. 003_strings.py

print("=== Ejemplos con el operador NOT ===\n")

# Ejemplo 1: NOT con comparación numérica
# True (porque 5 NO es mayor que 10)
resultado1 = not (5 > 10)
print(f"1. not (5 > 10) = {resultado1}")  # True - porque 5 > 10 es False, y not False = True

# Ejemplo 2: NOT con igualdad de texto
# False (porque "python" SÍ es igual a "python")
resultado2 = not ("python" == "python")
print(f"2. not ('python' == 'python') = {resultado2}")  # False - porque "python" == "python" es True, y not True = False

# Ejemplo 3: NOT con valor booleano directo
# True (porque NOT False es True)
resultado3 = not False
print(f"3. not False = {resultado3}")  # True - la negación directa de False es True

# Ejemplo 4: NOT con comparación numérica de desigualdad
# True (porque 15 NO es menor o igual a 10)
resultado4 = not (15 <= 10)
print(f"4. not (15 <= 10) = {resultado4}")  # True - porque 15 <= 10 es False, y not False = True

# Ejemplo 5: NOT con comparación de cadenas (diferentes)
# False (porque "Hola" NO es igual a "Adiós", lo cual es verdadero)
resultado5 = not ("Hola" != "Adiós")
print(f"5. not ('Hola' != 'Adiós') = {resultado5}")  # False - porque "Hola" != "Adiós" es True, y not True = False
