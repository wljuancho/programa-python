# Solución del Problema 5

Este proyecto calcula las horas semanales trabajadas por cuatro recursos y
clasifica cada jornada. Cada fila de la matriz contiene el nombre del recurso y
las horas de lunes a viernes.

## Regla de clasificación

- Más de 40 horas: `Sobretiempo`.
- 40 horas o menos: `Horario estándar`.

La función `calcular_jornada` suma las horas de una fila y retorna el total y
su clasificación. `main.py` recorre la matriz, aplica la función y muestra un
informe en la consola.

## Requisitos

Python 3 instalado. El proyecto no usa paquetes externos.

## Ejecutar

Desde esta carpeta:

```powershell
python main.py
```

## Ejecutar las pruebas

Desde esta carpeta:

```powershell
python -m unittest -v
```

Las pruebas cubren el límite exacto de 40 horas y una jornada que supera ese
límite.
