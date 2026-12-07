# Problema 5 – Horas trabajadas semanales

**Fundamentos de Programación (213022) – Fase 5 Evaluación Final POA**

**Autor:** Carlos Andrés Villegas Rodríguez
**Grupo:** 213022_2204
**Universidad:** UNAD

## Descripción

Matriz con 4 recursos y las horas trabajadas de lunes a viernes.
La función `calcular_jornada` suma el total semanal mediante un ciclo
acumulador y clasifica la jornada:

- Total > 40 horas → "Sobretiempo"
- Total <= 40 horas → "Horario estándar"

## Estructura

- `problema5.py` : solución completa (matriz, función e informe)

## Ejecución

Requiere Python 3.

    python problema5.py

## Salida esperada

    --- INFORME DE HORAS SEMANALES ---
    Recurso: Ana | Total: 40 horas | Clasificación: Horario estándar
    Recurso: Luis | Total: 45 horas | Clasificación: Sobretiempo
    Recurso: Marta | Total: 37 horas | Clasificación: Horario estándar
    Recurso: Pedro | Total: 45 horas | Clasificación: Sobretiempo
