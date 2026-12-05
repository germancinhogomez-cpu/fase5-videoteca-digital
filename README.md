# Fase 5 – Problema 4: Videoteca digital

**Universidad Nacional Abierta y a Distancia (UNAD)**  
**Curso:** Fundamentos de Programación  
**Código del curso:** 213022  
**Actividad:** Fase 5 – Evaluación Final POA

## Descripción

Este proyecto resuelve el problema 4 del Banco de Problemas de la Fase 5. Una videoteca digital almacena su catálogo en una matriz y se requiere contar cuántos títulos cumplen simultáneamente un criterio de calificación y un criterio de actualidad.

## Estructura de la matriz

Cada registro contiene los siguientes campos:

`[Título, Año de lanzamiento, Calificación (1 a 10), Género]`

El programa incluye ocho registros de ejemplo (el requisito mínimo es siete). Los datos y las calificaciones son ilustrativos y se utilizan para comprobar el funcionamiento del algoritmo.

## Criterios definidos para la prueba

- Calificación mínima: **8**.
- Año mínimo de lanzamiento: **2020**.
- Un título se cuenta únicamente cuando cumple **ambas condiciones**.

Estos umbrales están definidos en las constantes `CALIFICACION_MINIMA` y `ANIO_MINIMO` y se pueden modificar para realizar otras pruebas.

## Funcionamiento

La función `contar_titulos_populares_y_actuales()` recibe la matriz y los dos umbrales. Recorre los registros con un ciclo `for`, verifica la calificación y el año mediante el operador lógico `and`, incrementa un contador cuando se cumplen ambas condiciones y retorna el total.

La función `mostrar_catalogo()` presenta los registros y `ejecutar_programa()` coordina la ejecución.

## Requisitos

- Python 3.8 o superior.
- No requiere instalar librerías externas.

## Cómo ejecutar

Desde una terminal ubicada en la carpeta del proyecto, ejecutar:

```bash
python problema4_videoteca.py
```

En algunos equipos Windows puede ser necesario usar:

```bash
py problema4_videoteca.py
```

## Resultado esperado con los datos incluidos

El programa debe mostrar que **4 títulos** cumplen simultáneamente una calificación igual o superior a 8 y un año de lanzamiento igual o superior a 2020.

## Archivos

- `problema4_videoteca.py`: código fuente del programa.
- `README.md`: descripción e instrucciones del proyecto.
- `.gitignore`: archivos locales que Git debe ignorar.

---

Proyecto académico elaborado como solución del problema seleccionado para la Fase 5.
