# ==============================================================================
# Nombre del estudiante: Walter Aldemar Fonseca Romero
# Curso: Fundamentos de Programación (213022)
# Grupo: 213022_464
# Fase: Fase 5 - Evaluación Final POA
# Problema seleccionado: Problema 3 - Reabastecimiento de inventario
# ==============================================================================


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta de unidades a pedir para un artículo.
    Si el stock actual es menor al mínimo, retorna la diferencia; si no, retorna 0.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def evaluar_inventario(inventario: list) -> list:
    """
    Recorre la matriz de inventario y evalúa cuánto se debe pedir de cada artículo.
    Retorna una lista de tuplas con los datos procesados.
    """
    resultados = []
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        resultados.append((codigo, nombre, stock_actual, stock_minimo, cantidad_pedir))
    return resultados


def mostrar_informe(resultados: list) -> None:
    """
    Imprime en consola el reporte de reabastecimiento por artículo y un resumen final.
    """
    print("=" * 72)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 72)
    print(f"{'Código':<10} {'Artículo':<24} {'Actual':>8} {'Mínimo':>8} {'A pedir':>10}")
    print("-" * 72)

    articulos_a_pedir = 0
    total_unidades = 0

    for codigo, nombre, stock_actual, stock_minimo, cantidad_pedir in resultados:
        print(f"{codigo:<10} {nombre:<24} {stock_actual:>8} {stock_minimo:>8} {cantidad_pedir:>10}")
        if cantidad_pedir > 0:
            articulos_a_pedir += 1
            total_unidades += cantidad_pedir

    print("-" * 72)
    print(f"Artículos que requieren pedido : {articulos_a_pedir}")
    print(f"Total de unidades a solicitar  : {total_unidades}")
    print("=" * 72)


if __name__ == "__main__":
    # Matriz inicial: [Código, Nombre, Stock actual, Stock mínimo]
    # Incluye los 3 casos de prueba: menor al mínimo, mayor al mínimo e igual al mínimo
    inventario_inicial = [
        ["ART-001", "Teclado mecánico", 4, 10],      # Menor al mínimo -> pide 6
        ["ART-002", "Mouse inalámbrico", 15, 10],    # Mayor al mínimo -> pide 0
        ["ART-003", "Monitor 24 pulgadas", 8, 8],    # Igual al mínimo -> pide 0
        ["ART-004", "Cable HDMI 2m", 2, 12],         # Menor al mínimo -> pide 10
        ["ART-005", "Memoria USB 64GB", 5, 20],      # Menor al mínimo -> pide 15
    ]

    reporte_reabastecimiento = evaluar_inventario(inventario_inicial)
    mostrar_informe(reporte_reabastecimiento)