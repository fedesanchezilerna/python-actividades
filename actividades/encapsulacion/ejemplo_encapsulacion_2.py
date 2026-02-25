# EJEMPLO 2: Persona con Validación

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.__edad = edad  # Privado
    
    def set_edad(self, edad):
        if edad > 0:
            self.__edad = edad
        else:
            print("La edad debe ser positiva")
    
    def get_edad(self):
        return self.__edad


# Uso
persona = Persona("Juan", 25)
print(f"{persona.nombre} tiene {persona.get_edad()} años")
persona.set_edad(26)
persona.set_edad(-5)  # Rechaza: "La edad debe ser positiva"
