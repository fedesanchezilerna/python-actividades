"""
PRÁCTICA CONDICIONALES EN PYTHON
"""

print("=" * 70)
print("PRÁCTICA CONDICIONALES EN PYTHON - NexoraTech")
print("=" * 70)

print("\n[EJERCICIO 1] Condición simple (if)")
print("-" * 70)

horas_trabajadas = 8

if horas_trabajadas > 0:
    print(f"✓ Horas registradas correctamente: {horas_trabajadas} horas")

print("\n[EJERCICIO 2] Uso de if y else")
print("-" * 70)

hora_llegada = 810
hora_entrada = 800

if hora_llegada <= hora_entrada:
    print(f"✓ Empleado a tiempo. Hora de llegada: {hora_llegada}")
else:
    print(f"✗ Empleado retrasado. Hora de llegada: {hora_llegada}")

print("\n[EJERCICIO 3] Operadores lógicos (and)")
print("-" * 70)

horas = 10

if horas > 0 and horas <= 12:
    print(f"✓ Registro válido: {horas} horas (dentro del rango permitido)")
else:
    print(f"✗ Registro inválido: {horas} horas (fuera del rango permitido)")


print("\n[EJERCICIO 4] Uso de elif")
print("-" * 70)

minutos_retraso = 10

if minutos_retraso == 0:
    print(f"✓ {minutos_retraso} min: A tiempo")
elif minutos_retraso <= 15:
    print(f" {minutos_retraso} min: Retraso leve")
elif minutos_retraso <= 30:
    print(f" {minutos_retraso} min: Retraso moderado")
else:
    print(f"✗ {minutos_retraso} min: Retraso grave")

print("\n[EJERCICIO 5] Strings en condicionales")
print("-" * 70)

motivo_ausencia = "Enfermedad"

if motivo_ausencia:
    print(f"✓ Motivo de ausencia registrado: {motivo_ausencia}")
else:
    print(f"✗ Motivo de ausencia vacío")

print("\n[EJERCICIO 6] Uso de not")
print("-" * 70)

hora_salida = 1700

if not hora_salida == "":
    print(f"✓ Hora de salida registrada: {hora_salida}")
else:
    print(f" Hora de salida no registrada. ¡Debe registrar la hora de salida!")


print("\n" + "=" * 70)
print("FIN DE LA PRÁCTICA")
print("=" * 70)
