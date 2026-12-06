"""
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas - total semanal y clasificación de jornada
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Carlos Andrés Villegas Rodríguez - Grupo 213022_2204
"""

UMBRAL_HORAS = 40

# Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Ana",   8,  8, 8, 8, 8],   # 40 horas
    ["Luis", 10,  9, 9, 9, 8],   # 45 horas
    ["Marta", 7,  8, 7, 8, 7],   # 37 horas
    ["Pedro", 9, 10, 8, 9, 9],   # 45 horas
]


def calcular_jornada(horas_semana):
    """Suma las horas de la semana y clasifica la jornada laboral."""
    total = 0
    for horas_dia in horas_semana:      # estructura de repetición
        total += horas_dia              # acumulador

    if total > UMBRAL_HORAS:            # estructura de control
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


print("--- INFORME DE HORAS SEMANALES ---")
for recurso in matriz_horas:            # estructura de repetición
    nombre = recurso[0]                 # posición 0 = nombre
    horas = recurso[1:]                 # posiciones 1 a 5 = los 5 días
    total, clasificacion = calcular_jornada(horas)
    print(f"Recurso: {nombre} | Total: {total} horas | Clasificación: {clasificacion}")