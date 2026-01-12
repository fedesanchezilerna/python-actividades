# ====================================================================
# CONTEXTO DE DATOS - Listas principales
# ====================================================================

# Lista de alumnado (listas paralelas)
alumnos = ["Ana", "Carlos", "María", "Pedro", "Ana", "Lucía", "Juan", "Carlos", "Sofía", "Diego"]
edades = [19, 22, 21, 20, 23, 18, 24, 22, 19, 25]
cursos = ["DAM1", "DAM2", "DAW1", "DAM1", "DAW2", "DAM1", "DAW2", "DAM2", "DAW1", "DAM2"]

# Lista de módulos y profesores (listas paralelas)
modulos = ["Programación", "BBDD", "Acceso a Datos", "Desarrollo Móvil", "Proyecto", "IPO"]
profes = ["Prof. García", "Prof. Martínez", "Prof. López", "Prof. Rodríguez", "Prof. Fernández", "Prof. Sánchez"]

# Lista de matrículas
matriculas = ["M001", "M002", "M003", "M004", "M005", "M006", "M007", "M008", "M001", "M003"]

# Lista adicional de sedes
sedes = ["Madrid", "Barcelona", "Valencia", "Sevilla"]

# ====================================================================
# FUNCIONES DEL GESTOR
# ====================================================================

def alta_alumno():
    """A1. Alta de alumno/a - usa append"""
    print("\n=== ALTA DE ALUMNO/A ===")
    nombre = input("[NOMBRE] Nombre del alumno/a: ").strip().capitalize()
    try:
        edad = int(input("[EDAD] Edad: "))
        curso = input("[CURSO] Curso (DAM1, DAM2, DAW1, DAW2): ").strip().upper()
        
        # Usamos append para añadir a las tres listas paralelas
        alumnos.append(nombre)
        edades.append(edad)
        cursos.append(curso)
        
        print(f"Alumno/a {nombre} añadido/a correctamente.")
    except ValueError:
        print("Error: La edad debe ser un número.")

def baja_alumno():
    """A2. Baja de alumno/a - usa remove y pop"""
    print("\n=== BAJA DE ALUMNO/A ===")
    nombre = input("[NOMBRE] Nombre del alumno/a a dar de baja: ").strip().capitalize()
    
    try:
        # Usamos index para encontrar la posición
        indice = alumnos.index(nombre)
        
        # Usamos remove para eliminar de alumnos (primera coincidencia)
        alumnos.remove(nombre)
        # Usamos pop para eliminar de las listas paralelas por índice
        edades.pop(indice)
        cursos.pop(indice)
        
        print(f"Alumno/a {nombre} eliminado/a correctamente.")
    except ValueError:
        print(f"Error: El alumno/a '{nombre}' no existe en la lista.")

def cambio_curso():
    """A3. Cambio de curso - usa index"""
    print("\n=== CAMBIO DE CURSO ===")
    nombre = input("[NOMBRE] Nombre del alumno/a: ").strip().capitalize()
    
    try:
        # Usamos index para encontrar la posición
        indice = alumnos.index(nombre)
        curso_actual = cursos[indice]
        print(f"Curso actual de {nombre}: {curso_actual}")
        
        nuevo_curso = input("[CURSO] Nuevo curso (DAM1, DAM2, DAW1, DAW2): ").strip().upper()
        cursos[indice] = nuevo_curso
        
        print(f"Curso de {nombre} actualizado a {nuevo_curso}.")
    except ValueError:
        print(f"Error: El alumno/a '{nombre}' no existe en la lista.")

def listado_por_curso():
    """B4. Listado por curso - usa recorrido por índices"""
    print("\n=== LISTADO POR CURSO ===")
    curso_buscar = input("[CURSO] Introduce el curso (DAM1, DAM2, DAW1, DAW2): ").strip().upper()
    
    print(f"\nAlumnos/as de {curso_buscar}:")
    encontrados = False
    
    # Recorrido por índices
    for i in range(len(cursos)):
        if cursos[i] == curso_buscar:
            print(f"  - {alumnos[i]} ({edades[i]} años)")
            encontrados = True
    
    if not encontrados:
        print(f"  No hay alumnos en {curso_buscar}.")

def top_edades():
    """B5. Top edades - usa copy y sort"""
    print("\n=== TOP EDADES ===")
    
    # Usamos copy para no alterar la lista original
    edades_ordenadas = edades.copy()
    # Usamos sort para ordenar
    edades_ordenadas.sort()
    
    print(f"Edad menor: {edades_ordenadas[0]} años")
    print(f"Edad mayor: {edades_ordenadas[-1]} años")
    print(f"\nEdades originales (sin cambios): {edades}")

def conteo_repetidos():
    """B6. Conteo de repetidos - usa count"""
    print("\n=== CONTEO DE REPETIDOS ===")
    nombre = input("[NOMBRE] Nombre a buscar: ").strip().capitalize()
    
    # Usamos count para contar apariciones
    cantidad = alumnos.count(nombre)
    
    if cantidad > 0:
        print(f"El nombre '{nombre}' aparece {cantidad} vez/veces en la lista.")
    else:
        print(f"El nombre '{nombre}' no aparece en la lista.")

def busqueda_modulo():
    """B7. Búsqueda de módulo - usa index"""
    print("\n=== BÚSQUEDA DE MÓDULO ===")
    modulo = input("[MÓDULO] Nombre del módulo: ").strip().capitalize()
    
    try:
        # Usamos index para encontrar la posición
        indice = modulos.index(modulo)
        print(f"Módulo: {modulos[indice]}")
        print(f"Índice: {indice}")
        print(f"Profesor/a: {profes[indice]}")
    except ValueError:
        print(f"✗ Error: El módulo '{modulo}' no existe.")

def union_grupos():
    """C8. Unión de grupos - usa concatenación con +"""
    print("\n=== UNIÓN DE GRUPOS ===")
    
    # Crear listas de ejemplo
    alumnos_DAM = ["Roberto", "Elena", "Miguel"]
    alumnos_DAW = ["Laura", "Javier", "Carmen"]
    
    # Usamos + para concatenar listas
    alumnos_totales = alumnos_DAM + alumnos_DAW
    
    print(f"Alumnos DAM: {alumnos_DAM}")
    print(f"Alumnos DAW: {alumnos_DAW}")
    print(f"Alumnos totales: {alumnos_totales}")

def reverso_slicing():
    """C9. Reverso y slicing - usa reverse y slicing [::-1] y [:5]"""
    print("\n=== REVERSO Y SLICING ===")
    
    # Usamos slicing [::-1] para invertir (sin modificar original)
    alumnos_reverso = alumnos[::-1]
    print(f"Alumnos al revés: {alumnos_reverso}")
    
    # Usamos slicing [:5] para los primeros 5
    primeros_cinco = alumnos[:5]
    print(f"Primeros 5 alumnos: {primeros_cinco}")
    
    # También podemos usar reverse() sobre una copia
    copia_alumnos = alumnos.copy()
    copia_alumnos.reverse()
    print(f"Alumnos al revés (con reverse): {copia_alumnos}")

def limpieza_controlada():
    """C10. Limpieza controlada - usa clear"""
    print("\n=== LIMPIEZA CONTROLADA ===")
    
    print(f"Matrículas originales: {matriculas}")
    
    # Usamos copy para crear una copia
    matriculas_copia = matriculas.copy()
    print(f"Copia de matrículas: {matriculas_copia}")
    
    # Usamos clear para vaciar la copia
    matriculas_copia.clear()
    print(f"Copia después de clear(): {matriculas_copia}")
    print(f"Matrículas originales (sin cambios): {matriculas}")

def resumen_iilerna():
    """D11. Resumen IILERNA - usa count y len"""
    print("\n=== RESUMEN IILERNA ===")
    
    print(f"Total de alumnos: {len(alumnos)}")
    print(f"Total de módulos: {len(modulos)}")
    print(f"Total de matrículas: {len(matriculas)}")
    
    # Usamos count para contar grupos por curso
    print("\nAlumnos por curso:")
    print(f"  DAM1: {cursos.count('DAM1')} alumnos")
    print(f"  DAM2: {cursos.count('DAM2')} alumnos")
    print(f"  DAW1: {cursos.count('DAW1')} alumnos")
    print(f"  DAW2: {cursos.count('DAW2')} alumnos")

def profes_modulos():
    """D12. Profes y módulos - recorrido por índices"""
    print("\n=== PROFES Y MÓDULOS ===")
    
    for i in range(len(modulos)):
        print(f"{profes[i]} → {modulos[i]}")

def edades_por_tramo():
    """D13. Edades por tramo - usa recorridos y contadores"""
    print("\n=== EDADES POR TRAMO ===")
    
    # Contadores para cada tramo
    menores_20 = 0
    entre_20_24 = 0
    mayores_25 = 0
    
    # Recorremos la lista de edades
    for edad in edades:
        if edad < 20:
            menores_20 += 1
        elif 20 <= edad <= 24:
            entre_20_24 += 1
        else:
            mayores_25 += 1
    
    print(f"Menores de 20 años: {menores_20} alumnos")
    print(f"Entre 20 y 24 años: {entre_20_24} alumnos")
    print(f"25 años o más: {mayores_25} alumnos")

def normalizador():
    """D14. Normalizador - capitalizar nombres"""
    print("\n=== NORMALIZADOR DE NOMBRES ===")
    
    print(f"Nombres antes: {alumnos}")
    
    # Recorremos por índices y capitalizamos
    for i in range(len(alumnos)):
        alumnos[i] = alumnos[i].capitalize()
    
    print(f"Nombres después: {alumnos}")
    print("Todos los nombres están normalizados.")

def debugger_duplicados():
    """D15. Debugger de duplicados - conservando orden sin usar set"""
    print("\n=== DEBUGGER DE DUPLICADOS ===")

    print(f"Lista original: {alumnos}")
    
    # Crear lista sin duplicados conservando orden (sin usar set)
    sin_duplicados = []
    for nombre in alumnos:
        if nombre not in sin_duplicados:
            sin_duplicados.append(nombre)
    
    print(f"Sin duplicados: {sin_duplicados}")
    print(f"Total original: {len(alumnos)}, Sin duplicados: {len(sin_duplicados)}")

def mostrar_todos_alumnos():
    """Función auxiliar para mostrar todos los alumnos"""
    print("\n=== LISTADO COMPLETO DE ALUMNOS ===")
    if len(alumnos) == 0:
        print("No hay alumnos en el sistema.")
    else:
        for i in range(len(alumnos)):
            print(f"{i+1}. {alumnos[i]} - {edades[i]} años - {cursos[i]}")

# ====================================================================
# MENÚ PRINCIPAL
# ====================================================================

def menu_principal():
    """Menú interactivo para ejecutar todas las funcionalidades"""
    while True:
        print("\n" + "="*60)
        print("    GESTOR BÁSICO DE IILERNA - GESTIÓN CON LISTAS")
        print("="*60)
        print("\n[A] ALTAS, BAJAS Y CAMBIOS")
        print("  1. Alta de alumno/a")
        print("  2. Baja de alumno/a")
        print("  3. Cambio de curso")
        print("\n[B] CONSULTAS Y LISTADOS")
        print("  4. Listado por curso")
        print("  5. Top edades (mayor y menor)")
        print("  6. Conteo de repetidos")
        print("  7. Búsqueda de módulo")
        print("\n[C] OPERACIONES CON LISTAS")
        print("  8. Unión de grupos")
        print("  9. Reverso y slicing")
        print("  10. Limpieza controlada")
        print("\n[D] MINI-REPORTES")
        print("  11. Resumen IILERNA")
        print("  12. Profes y módulos")
        print("  13. Edades por tramo")
        print("  14. Normalizador de nombres")
        print("  15. Depurador de duplicados")
        print("\n[EXTRA]")
        print("  16. Mostrar todos los alumnos")
        print("  0. Salir")
        print("="*60)
        
        opcion = input("\n[OPCIÓN] Selecciona: ").strip()
        
        if opcion == "1":
            alta_alumno()
        elif opcion == "2":
            baja_alumno()
        elif opcion == "3":
            cambio_curso()
        elif opcion == "4":
            listado_por_curso()
        elif opcion == "5":
            top_edades()
        elif opcion == "6":
            conteo_repetidos()
        elif opcion == "7":
            busqueda_modulo()
        elif opcion == "8":
            union_grupos()
        elif opcion == "9":
            reverso_slicing()
        elif opcion == "10":
            limpieza_controlada()
        elif opcion == "11":
            resumen_iilerna()
        elif opcion == "12":
            profes_modulos()
        elif opcion == "13":
            edades_por_tramo()
        elif opcion == "14":
            normalizador()
        elif opcion == "15":
            debugger_duplicados()
        elif opcion == "16":
            mostrar_todos_alumnos()
        elif opcion == "0":
            print("\n¡Hasta pronto!")
            break
        else:
            print("\nOpción no válida. Intenta de nuevo.")
        
        input("\n[ENTER] para continuar")

# ====================================================================
# EJECUCIÓN DEL PROGRAMA
# ====================================================================

if __name__ == "__main__":
    print("\nBienvenido/a al Gestor Básico de IILERNA!")
    menu_principal()
