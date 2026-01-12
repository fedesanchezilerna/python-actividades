# Actividad práctica: Conociéndome con Python
# Programa completo que incluye todas las partes de la actividad

print("=" * 50)
print("    ACTIVIDAD: CONOCIÉNDOME CON PYTHON")
print("=" * 50)

# ===== PARTE 1 – DATOS PERSONALES =====
print("\nPARTE 1 – DATOS PERSONALES")

# 1. Crear tres variables para guardar información personal
nombre_completo = "Federico Sánchez"
edad = 30
es_estudiante = True

# 2. Mostrar la información en pantalla con frases personalizadas
print(f"Mi nombre completo es: {nombre_completo}")
print(f"Tengo {edad} años")
print(f"¿Soy estudiante? {es_estudiante}")

# 3. Usar la función type() para mostrar el tipo de dato de cada variable
print("\nTipos de datos:")
print(f"  - nombre_completo: {type(nombre_completo)}")
print(f"  - edad: {type(edad)}")
print(f"  - es_estudiante: {type(es_estudiante)}")

# 4. Cambiar el valor de una variable y mostrar nuevamente el resultado
edad = 35
print(f"\nDespués de cambiar la edad: {edad} años")

# ===== PARTE 2 – GUSTOS PERSONALES =====
print("\nPARTE 2 – GUSTOS PERSONALES")

# 1. Pedir al usuario tres cosas que le gusten
print("Ingresa tres cosas que te gusten:")
gusto1 = input("  Primera cosa que te gusta: ")
gusto2 = input("  Segunda cosa que te gusta: ")
gusto3 = input("  Tercera cosa que te gusta: ")

# 2. Guardar las respuestas en una lista llamada gustos
gustos = [gusto1, gusto2, gusto3]

# 3. Mostrar la lista completa en pantalla
print(f"\nTus gustos son: {gustos}")

# 4. Usar la función len() para mostrar cuántos elementos tiene la lista
print(f"Tienes {len(gustos)} gustos registrados")

# 5. Crear una nueva lista llamada gustos_modificados que repita los gustos dos veces
gustos_modificados = gustos * 2

# 6. Mostrar el resultado
print(f"Gustos duplicados: {gustos_modificados}")
# Al multiplicar una lista por 2, se duplican todos los elementos

# ===== PARTE 3 – COMIDAS FAVORITAS =====
print("\nPARTE 3 – COMIDAS FAVORITAS")

# 1. Crear una tupla llamada comidas_favoritas con tres comidas
comidas_favoritas = ("Pizza", "Pasta", "Milanesas de mi abuela")

# 2. Mostrar la tupla completa
print(f"Mis comidas favoritas son: {comidas_favoritas}")

# 3. Comentario sobre intentar cambiar la tupla
print("Nota: Las tuplas son inmutables, no se pueden modificar después de creadas")

# 4. Usar len() para contar cuántas comidas hay en la tupla
print(f"Tengo {len(comidas_favoritas)} comidas favoritas registradas")

# ===== PARTE 4 – CONJUNTO DE NÚMEROS =====
print("\nPARTE 4 – CONJUNTO DE NÚMEROS")

# 1. Crear un set llamado numeros con algunos números repetidos
numeros = {1, 2, 2, 3, 4, 4, 5}

# 2. Mostrar el conjunto y observar qué sucede con los valores duplicados
print(f"Conjunto original: {numeros}")
print("Números duplicados se eliminan automáticamente")

# 3. Agregar otro número al conjunto
numeros = numeros | {6}

# 4. Mostrar nuevamente el conjunto
print(f"Conjunto después de agregar el 6: {numeros}")

# Los conjuntos no permiten elementos duplicados, por eso se eliminan automáticamente

# ===== PARTE 5 – TIPOS DE DATOS Y RESUMEN =====
print("\nPARTE 5 – TIPOS DE DATOS Y RESUMEN")

# 1. Usar type() para mostrar el tipo de dato de cada estructura
print("Tipos de datos de las estructuras:")
print(f"  - nombre: {type(nombre_completo)}")
print(f"  - gustos (lista): {type(gustos)}")
print(f"  - comidas_favoritas (tupla): {type(comidas_favoritas)}")
print(f"  - numeros (conjunto): {type(numeros)}")

# 2. Crear una lista resumen que contenga las tres estructuras principales
resumen = [gustos, comidas_favoritas, numeros]

# 3. Mostrar el contenido de resumen
print(f"\nResumen de estructuras: {resumen}")
print("Python permite combinar diferentes tipos de datos en una misma lista")

# ===== PARTE 6 – RETO DE LÓGICA =====
print("\nPARTE 6 – RETO DE LÓGICA")

# 1. Usar la edad guardada en la parte 1
print(f"Edad actual: {edad - 5} años") # Reestablezco la edad original para el reto

# 2. Escribir un bloque de código que imprima un mensaje diferente según la edad
if edad < 18:
    print("Clasificación: Eres menor de edad.")
elif edad >= 18 and edad <= 30:
    print("Clasificación: Eres joven.")
else:
    print("Clasificación: Eres adulto.")

# 3. Usar operadores lógicos para combinar condiciones
if edad < 18 or edad > 65:
    print("Tienes descuentos especiales disponibles.")
else:
    print("Pagas precio completo.")