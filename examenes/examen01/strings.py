# Federico Sánchez Vidarte
# Strings

# Pide al usuario una frase y muestra cuántas veces aparece la letra 'a' usando el método count()
frase = input("Ingresa una frase: ")
print(f"La letra 'a' aparece {frase.count('a')} veces.")

# Pide una palabra y la convierte a mayúsculas, minúsculas y capitalizada:
palabra = input("Ingresa una palabra: ")

# Mayúsculas
print(f"En mayúsculas: {palabra.upper()}")

# Minúsculas
print(f"En minúsculas: {palabra.lower()}")

# Capitalizada
print(f"Capitalizada: {palabra.capitalize()}")