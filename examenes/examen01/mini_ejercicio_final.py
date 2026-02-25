# Federico Sánchez Vidarte
# Mini ejercicio final

# Solicta al usuario su nombre, edad y ciudad:
nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
ciudad = input("Ingresa tu ciudad: ")

# Guarda los datos en una lista llamada datos_usuario
datos_usuario = [nombre, edad, ciudad]

# Muestra la lista completa
print("Datos del usuario:", datos_usuario)

# Muestra un mensaje formateado usando f-strings 
print(f"Me llamo {datos_usuario[0]}, tengo {datos_usuario[1]} años y vivo en {datos_usuario[2]}.")

# Muestra cuántos elementos tiene la lista usando len()
print("Número de elementos en la lista:", len(datos_usuario))