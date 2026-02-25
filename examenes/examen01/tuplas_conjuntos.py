# Federico Sanchez Vidarte
# Tuplas y conjuntos

# Crea una tupla con 4 elementos (colores y números)
tupla = ("rojo", "azul", 7, 42)

# Muestra la tupla completa
print(tupla)

# Muestra el primer y último elemento usando índices
print(tupla[0], tupla[-1])

# Muestra cuántos elementos tiene la tupla usando len()
print(len(tupla))

# Crea un set con al menos 5 elementos, incluyendo uno repetido
conjunto = {"manzana", "banana", "naranja", "manzana", "pera"}

# Muestra el set
print(conjunto) # manzana solo aparece una vez

# Agrega un elemento usando .add()
conjunto.add("kiwi")
print(conjunto)

# Elimina un elemento usando .remove() o .discard()
conjunto.remove("banana")
print(conjunto)