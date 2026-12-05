"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación - UNAD
Problema 4: Videoteca digital

La matriz almacena: [Título, Año de lanzamiento, Calificación, Género].
Se cuentan los títulos que cumplen simultáneamente:
- Calificación mayor o igual al umbral definido.
- Año de lanzamiento mayor o igual al año límite definido.
"""

# Umbrales definidos para el ejercicio
CALIFICACION_MINIMA = 8
ANIO_MINIMO = 2020

# Matriz de datos de ejemplo: [Título, Año, Calificación, Género]
# Las calificaciones son datos ilustrativos para probar el algoritmo.
catalogo = [
    ["Horizonte azul", 2021, 9.0, "Drama"],
    ["Código secreto", 2019, 8.7, "Suspenso"],
    ["Planeta vivo", 2022, 8.5, "Documental"],
    ["La última estación", 2020, 7.8, "Drama"],
    ["Misión orbital", 2023, 9.2, "Ciencia ficción"],
    ["Sombras del ayer", 2018, 8.1, "Misterio"],
    ["Un nuevo comienzo", 2024, 8.0, "Comedia"],
    ["Camino al norte", 2020, 6.9, "Aventura"]
]


def contar_titulos_populares_y_actuales(matriz, calificacion_minima, anio_minimo):
    """
    Recorre la matriz y cuenta los títulos que cumplen los dos criterios.
    Retorna la cantidad total de títulos que cumplen simultáneamente.
    """
    contador = 0

    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and anio >= anio_minimo:
            contador += 1

    return contador


def mostrar_catalogo(matriz):
    """Muestra los registros almacenados en la matriz."""
    print("\nCATÁLOGO DE LA VIDEOTECA")
    print("-" * 67)
    print(f"{'Título':25} {'Año':6} {'Calificación':14} {'Género'}")
    print("-" * 67)

    for pelicula in matriz:
        print(f"{pelicula[0]:25} {pelicula[1]:6} {pelicula[2]:14.1f} {pelicula[3]}")


def ejecutar_programa():
    """Función principal: muestra el catálogo y presenta el resultado."""
    print("SISTEMA DE CONSULTA DE VIDEOTECA DIGITAL")
    mostrar_catalogo(catalogo)

    total = contar_titulos_populares_y_actuales(
        catalogo,
        CALIFICACION_MINIMA,
        ANIO_MINIMO
    )

    print("\nCRITERIOS DE SELECCIÓN")
    print(f"Calificación mínima: {CALIFICACION_MINIMA}")
    print(f"Año mínimo de lanzamiento: {ANIO_MINIMO}")

    print("\nRESULTADO")
    print(
        "Cantidad de títulos que cumplen ambos criterios:",
        total
    )


if __name__ == "__main__":
    ejecutar_programa()
