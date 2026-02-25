# 010_diccionarios_condicionales_bucles.py
# Actividad: Gestión de alumnos con diccionarios, condicionales y bucles

# Estructura inicial: Diccionario principal para almacenar alumnos
alumnos = {}

# Parte 1 – Crear alumnos (Al menos 3 iniciales)
alumnos["fede"] = {
    "nombre": "Federico",
    "edad": 30,
    "curso": "DAM2",
    "lenguajes": {"Python", "Java"},
    "nota": 10
}
alumnos["sara"] = {
    "nombre": "Sara",
    "edad": 24,
    "curso": "DAM2",
    "lenguajes": {"Java", "Python"},
    "nota": 9
}
alumnos["wlaimer"] = {
    "nombre": "Wlaimer",
    "edad": 22,
    "curso": "DAM1",
    "lenguajes": {"Javascript", "C#"},
    "nota": 3.5
}
alumnos["dani"] = {
    "nombre": "Dani",
    "edad": 32,
    "curso": "DAM1",
    "lenguajes": {"Javascript", "C#"},
    "nota": 7.5
}

# Parte 5 – While con menú (Bucle principal)
while True:
    print("\n" + "="*35)
    print("SISTEMA DE GESTIÓN ACADÉMICA")
    print("="*35)
    print("1. Mostrar alumnos")
    print("2. Buscar alumno")
    print("3. Añadir alumno")
    print("4. Filtrar alumnos (Reto 18 años y nota >= 7)")
    print("5. Salir")
    
    opcion = input("\nSeleccione una opción: ")
    
    if opcion == "1":
        # Parte 2 – Mostrar alumnos
        # Parte 3 – Condicionales sobre notas
        print("\n--- LISTADO DE ALUMOS ---")
        if not alumnos:
            print("No hay alumnos registrados.")
        else:
            for info in alumnos.values():
                print(f"\nAlumno: {info['nombre']}")
                print(f"Edad: {info['edad']}")
                print(f"Curso: {info['curso']}")
                # Convertimos el set a string separado por comas
                print(f"Lenguajes: {', '.join(info['lenguajes'])}")
                
                # Clasificación de la nota (Parte 3)
                nota = info['nota']
                if nota < 5:
                    calificacion = "Suspenso"
                elif nota >= 5 and nota < 7:
                    calificacion = "Aprobado"
                elif nota >= 7 and nota < 9:
                    calificacion = "Notable"
                else:
                    calificacion = "Sobresaliente"
                
                print(f"Nota media: {nota} - {calificacion}")
        
        # Reto final: Mostrar la media de notas de todos los alumnos
        if alumnos:
            total_notas = sum(a['nota'] for a in alumnos.values())
            media_total = total_notas / len(alumnos)
            print(f"\nMedia global de todos los alumnos: {media_total:.2f}")

    elif opcion == "2":
        # Parte 6 – Buscar alumno
        nombre_buscar = input("\nIntroduce el nombre del alumno a buscar: ").strip().lower()
        if nombre_buscar in alumnos:
            info = alumnos[nombre_buscar]
            print(f"\nInformación encontrada:")
            print(f"Nombre: {info['nombre']}")
            print(f"Edad: {info['edad']}")
            print(f"Curso: {info['curso']}")
            print(f"Lenguajes: {', '.join(info['lenguajes'])}")
            print(f"Nota: {info['nota']}")
        else:
            print("\nAlumno no encontrado.")

    elif opcion == "3":
        # Parte 7 – Añadir alumno
        print("\n--- AÑADIR NUEVO ALUMNO ---")
        # Parte 8 – Uso de break (aunque usamos 'continue' para volver al menú)
        nombre_nuevo = input("Nombre (o escribe 'salir' para cancelar): ").strip()
        
        if nombre_nuevo.lower() == "salir":
            print("Operación cancelada. Volviendo al menú...")
            continue # Vuelve al inicio del bucle while
            
        try:
            edad_nueva = int(input("Edad: "))
            curso_nuevo = input("Curso: ")
            lenguajes_input = input("Lenguajes (separados por comas): ")
            # Convertimos la entrada en un set (Parte 7)
            lenguajes_set = set(lang.strip() for lang in lenguajes_input.split(",") if lang.strip())
            nota_nueva = float(input("Nota media: "))
            
            # Guardamos en el diccionario usando el nombre en minúsculas como clave
            alumnos[nombre_nuevo.lower()] = {
                "nombre": nombre_nuevo,
                "edad": edad_nueva,
                "curso": curso_nuevo,
                "lenguajes": lenguajes_set,
                "nota": nota_nueva
            }
            print(f"\nAlumno '{nombre_nuevo}' añadido con éxito.")
        except ValueError:
            print("\nError: La edad debe ser un número entero y la nota un número decimal.")

    elif opcion == "4":
        # Parte 4 – Filtrar alumnos
        print("\n--- ALUMNOS FILTRADOS (>18 años y Nota >= 7) ---")
        encontrados = False
        for info in alumnos.values():
            if info['edad'] > 18 and info['nota'] >= 7:
                print(f"- {info['nombre']} (Edad: {info['edad']}, Nota: {info['nota']})")
                encontrados = True
        
        if not encontrados:
            print("No se encontraron alumnos que cumplan el criterio.")

    elif opcion == "5":
        print("Saliendo del programa...")
        break # Finaliza el bucle while
    
    else:
        print("Opción no válida. Por favor, selecciona del 1 al 5.")
