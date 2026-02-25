# Federico Sánchez Vidarte - DAM - 2°
# Examen Python - 16 de febrero de 2026

# Sistema de Gestión de Alumnos y Cursos

# Tupla de cursos disponibles
CURSOS_DISPONIBLES = ("Python", "Redes", "Linux", "Seguridad", "Bases de Datos")

class Alumno:
    """Clase que representa un alumno del centro"""
    def __init__(self, nombre, dni, edad):
        self.nombre = nombre
        self.dni = dni
        self.edad = edad
        self.cursos = set()  # SET para evitar cursos duplicados

    def mostrar_ficha(self):
        """Muestra la ficha completa del alumno"""
        print(f"\n--- FICHA DEL ALUMNO ---")
        print(f"DNI: {self.dni}")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Cursos matriculados: {', '.join(self.cursos) if self.cursos else '(sin cursos)'}")
        print("-------------------------")


def mostrar_menu():
    """Muestra el menú principal"""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar alumno")
    print("2. Matricular alumno en curso")
    print("3. Mostrar ficha de alumno")
    print("4. Listar alumnos (resumen)")
    print("5. Estadísticas")
    print("6. Salir")
    print("-------------------")


def pedir_dni():
    """Solicita y valida un DNI no vacío"""
    while True:
        dni = input("Introduce el DNI: ").strip()
        if dni:
            return dni
        print("El DNI no puede estar vacío.")


def agregar_alumno(alumnos):
    """Agrega un nuevo alumno al sistema"""
    print("\n--- AGREGAR ALUMNO ---")
    
    # Pedir DNI
    dni = pedir_dni()
    
    # Verificar si ya existe
    if dni in alumnos:
        print("Ya existe un alumno con ese DNI")
        return
    
    # Pedir nombre
    while True:
        nombre = input("Introduce el nombre: ").strip()
        if nombre:
            break
        print("El nombre no puede estar vacío.")
    
    # Pedir edad
    while True:
        try:
            edad = int(input("Introduce la edad: "))
            break
        except ValueError:
            print("La edad debe ser un número entero válido.")
    
    # Crear alumno y agregarlo al diccionrio (clave: DNI, valor: objeto Alumno)
    alumnos[dni] = Alumno(nombre, dni, edad)
    print(f"Alumno {nombre} agregado correctamente.")


def matricular_alumno(alumnos):
    """Matricula un alumno en un curso"""
    print("\n--- MATRICULAR ALUMNO EN CURSO ---")
    
    # Pedir DNI
    dni = pedir_dni()
    
    # Verificar que el alumno existe en el diccionario
    if dni not in alumnos:
        print("Alumno no encontrado")
        return
    
    # Mostrar cursos disponibles (TUPLA)
    print("\nCursos disponibles:")
    for i, curso in enumerate(CURSOS_DISPONIBLES, 1):
        print(f"{i}. {curso}")
    
    curso = input("\nIntroduce el nombre del curso: ").strip()
    
    # Validar que el curso está en la tupla de cursos disponibles
    if curso not in CURSOS_DISPONIBLES:
        print("Curso inválido")
        return
    
    # Agregar curso al SET (automáticamente evita duplicados)
    alumno = alumnos[dni]
    if curso in alumno.cursos:
        print(f"El alumno ya está matriculado en {curso}")
    else:
        alumno.cursos.add(curso)
        print(f"Alumno matriculado en {curso} correctamente.")


def mostrar_ficha_alumno(alumnos):
    """Muestra la ficha completa de un alumno"""
    print("\n--- MOSTRAR FICHA DE ALUMNO ---")
    
    dni = pedir_dni()
    
    # Buscar alumno en DICCIONARIO
    if dni not in alumnos:
        print("Alumno no encontrado")
        return
    
    # Mostrar ficha usando el método de la clase
    alumnos[dni].mostrar_ficha()


def listar_alumnos(alumnos):
    """Lista todos los alumnos con resumen"""
    print("\n--- LISTA DE ALUMNOS ---")
    
    if not alumnos:
        print("No hay alumnos registrados.")
        return
    
    # Recorrer diccionario para mostrar DNI, nombre y número de cursos
    for dni, alumno in alumnos.items():
        num_cursos = len(alumno.cursos)  # Contar elementos del SET
        print(f"{dni} - {alumno.nombre} - {num_cursos} curso(s)")


def mostrar_estadisticas(alumnos):
    """Muestra estadísticas del sistema"""
    print("\n--- ESTADÍSTICAS ---")
    
    # Total de alumnos
    total_alumnos = len(alumnos)
    print(f"Total de alumnos: {total_alumnos}")
    
    # Total de cursos disponibles
    total_cursos_disponibles = len(CURSOS_DISPONIBLES)
    print(f"Total de cursos disponibles: {total_cursos_disponibles}")
    
    # Curso más repetido
    if not alumnos:
        print("Curso más repetido: No hay matrículas")
        return
    
    # Contar cuántas veces aparece cada curso (recorrer SETs de todos los alumnos)
    contador_cursos = {}
    for alumno in alumnos.values():
        for curso in alumno.cursos:
            contador_cursos[curso] = contador_cursos.get(curso, 0) + 1
    
    if not contador_cursos:
        print("Curso más repetido: No hay matrículas")
    else:
        curso_mas_repetido = max(contador_cursos, key=contador_cursos.get)
        veces = contador_cursos[curso_mas_repetido]
        print(f"Curso más repetido: {curso_mas_repetido} ({veces} alumno(s))")


def main():
    """Función principal que ejecuta el programa"""
    alumnos = {}
    
    print("=== SISTEMA DE GESTIÓN DE ALUMNOS ===")
    
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-6): ").strip()
        
        try:
            if opcion == "1":
                agregar_alumno(alumnos)
            elif opcion == "2":
                matricular_alumno(alumnos)
            elif opcion == "3":
                mostrar_ficha_alumno(alumnos)
            elif opcion == "4":
                listar_alumnos(alumnos)
            elif opcion == "5":
                mostrar_estadisticas(alumnos)
            elif opcion == "6":
                print("\nHasta luego!")
                break
            else:
                print("Opción no válida. Intenta de nuevo.")
        except Exception as e:
            print(f"Error inesperado: {e}")
        finally:
            pass


if __name__ == "__main__":
    main()
