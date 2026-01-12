# Actividad: Trabajando con Listas en Python

print("=" * 60)
print("ACTIVIDAD: LISTAS EN PYTHON")
print("=" * 60)

# 2. Declaración de listas
print("\n1. DECLARACIÓN DE LISTAS")
print("-" * 60)

# Lista de números con algunos repetidos
numbers = [5, 12, 8, 5, 23, 8, 15, 5, 8]
print(f"Lista numbers: {numbers}")

# Lista person con edad, altura, nombre y apellido
person = [25, 1.75, "Federico", "Sánchez"]
print(f"Lista person: {person}")

# 3. Análisis de las listas (longitud y tipo)
print("\n2. ANÁLISIS DE LAS LISTAS")
print("-" * 60)

# Análisis de numbers
print(f"Longitud de numbers: {len(numbers)}")
print(f"Tipo de dato de numbers: {type(numbers)}")

# Análisis de person
print(f"Longitud de person: {len(person)}")
print(f"Tipo de dato de person: {type(person)}")

# 4. Acceso a elementos específicos de person
print("\n3. ACCESO A ELEMENTOS ESPECÍFICOS DE PERSON")
print("-" * 60)

print(f"Primer elemento (índice 0): {person[0]}")
print(f"Segundo elemento (índice 1): {person[1]}")
print(f"Penúltimo elemento (índice -2): {person[-2]}")
print(f"Último elemento (índice -1): {person[-1]}")

# 5. Aplicación de funciones y métodos
print("\n4. FUNCIONES Y MÉTODOS SOBRE LISTAS")
print("-" * 60)

# Contar apariciones de un número específico
numero_a_contar = 5
apariciones = numbers.count(numero_a_contar)
total_elementos = len(numbers)

print(f"Número a buscar: {numero_a_contar}")
print(f"Apariciones de {numero_a_contar}: {apariciones}")
print(f"Total de elementos en numbers: {total_elementos}")
print(f"Proporción: {apariciones}/{total_elementos} = {apariciones/total_elementos:.2%}")

# Análisis adicional
print(f"\nOtros análisis:")
print(f"El número 8 aparece: {numbers.count(8)} veces")
print(f"El número 12 aparece: {numbers.count(12)} veces")

# 6. Desempaquetado de la lista person
print("\n5. DESEMPAQUETADO DE LA LISTA PERSON")
print("-" * 60)

# Desempaquetado en orden
edad, altura, nombre, apellido = person
print("Desempaquetado en orden:")
print(f"Edad: {edad}")
print(f"Altura: {altura} m")
print(f"Nombre: {nombre}")
print(f"Apellido: {apellido}")

# 7. Reto adicional: Desempaquetado en orden distinto
print("\n6. RETO ADICIONAL: DESEMPAQUETADO EN ORDEN DISTINTO")
print("-" * 60)

# Usando índices para cambiar el orden
apellido_reto = person[3]
nombre_reto = person[2]
edad_reto = person[0]
altura_reto = person[1]

print("Desempaquetado con orden modificado (apellido, nombre, edad, altura):")
print(f"Apellido: {apellido_reto}")
print(f"Nombre: {nombre_reto}")
print(f"Edad: {edad_reto}")
print(f"Altura: {altura_reto} m")

# Otra forma: desempaquetado directo en orden inverso
print("\nDesempaquetado en orden totalmente inverso:")
apellido_inv, nombre_inv, altura_inv, edad_inv = person[::-1]
print(f"Apellido: {apellido_inv}")
print(f"Nombre: {nombre_inv}")
print(f"Altura: {altura_inv} m")
print(f"Edad: {edad_inv}")

print("\n" + "=" * 60)
print("FIN DE LA ACTIVIDAD")
print("=" * 60)
