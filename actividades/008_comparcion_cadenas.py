# Federico Sánchez Vidarte - 2º DAM
# Actividad comparacion_cadenas Python

# Comparaciones básicas
# 1. Resultados:
print("Hola" > "Python")      # False - "H"(72) < "P"(80) en ASCII
print("Hola" < "Python")      # True - "H"(72) < "P"(80) en ASCII  
print("Hola" >= "Hola")       # True - son iguales
print("Hola" <= "Python")     # True - "H" < "P"
print("Hola" == "Hola")       # True - son exactamente iguales
print("Hola" != "Python")     # True - son diferentes

# 2. ¿Por qué "Hola" < "Python" es True y "Hola" > "Python" es False?
# Se compara el primer carácter de cada cadena

print("\n--- Comparación con minúsculas ---")
# 3 y 4. ¿Qué sucede con minúsculas?
print("Hola" == "hola")   # False - Python es sensible a mayúsculas/minúsculas
print("hola" < "Python")  # False - "h"(104) > "P"(80), minúsculas > mayúsculas

# 5. ¿Qué hace Python internamente para comparar textos?
# Python compara carácter por carácter usando sus códigos ASCII/Unicode
# Va de izquierda a derecha hasta encontrar una diferencia
# Si una cadena es prefijo de otra, la más corta es menor

print("\n--- Análisis con ord() ---")
# 6, 7, 8. ¿Qué representan estos números?
print(ord("H"))  # 72 - código ASCII de "H"
print(ord("P"))  # 80 - código ASCII de "P"
# Estos números representan los códigos ASCII de cada carácter
# ASCII es un estándar que asigna un número a cada carácter

print("\n--- Ejemplos adicionales ---")
# 9. Explicación de estos resultados:
print("a" < "b")         # True - "a"(97) < "b"(98) en ASCII
print("Z" < "a")         # True - "Z"(90) < "a"(97), mayúsculas van antes
print("Casa" > "casa")   # False - "C"(67) < "c"(99), mayúsculas < minúsculas
print("Python" > "Py")   # True - cuando una cadena es prefijo de otra, la más larga es mayor