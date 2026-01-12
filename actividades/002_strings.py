# Práctica de métodos de cadenas en Python
# Métodos: capitalize(), upper(), count(), isnumeric(), lower(), isupper(), startswith()

# Almacenar una palabra en la variable language
language = "python"

# 1. La palabra con la primera letra en mayúscula
print("1. Primera letra en mayúscula:", language.capitalize())

# 2. La palabra completamente en mayúsculas
print("2. Palabra en mayúsculas:", language.upper())

# 3. Cuántas veces aparece la letra "t" en la palabra
print("3. Número de veces que aparece 't':", language.count("t"))

# 4. Si la palabra está formada únicamente por números
print("4. ¿La palabra está formada solo por números?:", language.isnumeric())

# 5. Una comprobación numérica usando el texto "1"
print("5. ¿El texto '1' es numérico?:", "1".isnumeric())

# 6. La palabra en minúsculas
print("6. Palabra en minúsculas:", language.lower())

# 7. Si la palabra está completamente en mayúsculas
print("7. ¿La palabra está en mayúsculas?:", language.isupper())

# 8. Si la palabra comienza con "py"
print("8. ¿La palabra comienza con 'py'?:", language.startswith("py"))
