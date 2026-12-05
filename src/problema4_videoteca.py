"""
Curso: Fundamentos de Programación (213022) - UNAD
Evaluación Final POA - Fase 5
Solución al Problema 4: Videoteca digital.
"""


def obtener_catalogo_videoteca() -> list[list]:
    """Retorna la matriz inicial con al menos 7 títulos de la videoteca."""
    return [
        ["Señal en la Niebla", 2022, 8.7, "Ciencia Ficción"],
        ["Ecos del Campus", 2019, 7.2, "Misterio"],
        [" Horizonte Digital", 2024, 9.1, "Drama"],
        ["Código Nocturno", 2021, 8.5, "Suspenso"],
        ["Clásico de Medianoche", 1998, 9.4, "Terror"],
        ["Ruta del Sol", 2023, 6.8, "Aventura"],
        ["Último Turno", 2025, 8.9, "Ciencia Ficción"],
        ["Frecuencia Cero", 2020, 7.9, "Documental"],
    ]


def contar_titulos_filtrados(
    catalogo: list[list],
    umbral_calificacion: float,
    anio_limite: int,
) -> tuple[int, list[list]]:
    """
    Cuenta cuántos títulos cumplen simultáneamente con:
    - calificación >= umbral_calificacion
    - año de lanzamiento >= anio_limite
    """
    total_cumplen = 0
    titulos_cumplen = []

    for fila in catalogo:
        titulo = str(fila[0]).strip()
        anio_lanzamiento = int(fila[1])
        calificacion = float(fila[2])
        genero = str(fila[3]).strip()

        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            total_cumplen += 1
            titulos_cumplen.append([titulo, anio_lanzamiento, calificacion, genero])

    return total_cumplen, titulos_cumplen


def leer_float_seguro(mensaje: str, valor_por_defecto: float) -> float:
    """Lee un número decimal o usa un valor por defecto si se deja vacío."""
    entrada = input(mensaje).strip()
    if entrada == "":
        return valor_por_defecto
    return float(entrada.replace(",", "."))


def leer_entero_seguro(mensaje: str, valor_por_defecto: int) -> int:
    """Lee un año entero o usa un valor por defecto si se deja vacío."""
    entrada = input(mensaje).strip()
    if entrada == "":
        return valor_por_defecto
    return int(entrada)


def main() -> None:
    catalogo = obtener_catalogo_videoteca()

    print("=== VIDEOTECA DIGITAL — EVALUACIÓN DE POPULARIDAD Y ACTUALIDAD ===")
    print(f"Total de títulos registrados en la matriz: {len(catalogo)}\n")

    umbral_calificacion = leer_float_seguro(
        "Ingrese el umbral mínimo de calificación (1 a 10) [Enter = 8.0]: ",
        8.0,
    )
    anio_limite = leer_entero_seguro(
        "Ingrese el año límite de lanzamiento [Enter = 2021]: ",
        2021,
    )

    total, coincidencias = contar_titulos_filtrados(
        catalogo, umbral_calificacion, anio_limite
    )

    print("\n--- RESULTADO ---")
    print(
        f"Número total de títulos que cumplen ambos criterios "
        f"(calificación >= {umbral_calificacion} y año >= {anio_limite}): {total}"
    )

    if coincidencias:
        print("\nTítulos que cumplen los criterios:")
        for pelicula in coincidencias:
            print(
                f"- {pelicula[0]} ({pelicula[1]}) | Calificación: {pelicula[2]} | "
                f"Género: {pelicula[3]}"
            )
    else:
        print("Ningún título cumplió simultáneamente con ambos criterios.")


if __name__ == "__main__":
    main()