# ==============================================================================
# Curso: Fundamentos de Programación (213022) - UNAD
# Fase 5: Evaluación Final POA - Problema 3 (Gestión de Inventario)
# ==============================================================================

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a solicitar para reabastecer un artículo.
    Si el stock actual es menor al mínimo requerido, retorna la diferencia;
    en caso contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario, calcula la cantidad a pedir para cada
    artículo y muestra el informe en pantalla.
    """
    print("=" * 55)
    print(f"{'REPORTE DE REABASTECIMIENTO DE INVENTARIO':^55}")
    print("=" * 55)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>20}")
    print("-" * 55)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>15} unid.")

    print("=" * 55)


def main():
    # Matriz con formato: [Código, Nombre del artículo, Stock actual, Stock mínimo]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 8, 15],
        ["ART-002", "Mouse Inalámbrico", 20, 15],
        ["ART-003", "Monitor LED 24 pulgadas", 4, 10],
        ["ART-004", "Cable HDMI 2 metros", 12, 12],
        ["ART-005", "Memoria USB 64 GB", 5, 25],
        ["ART-006", "Diadema con Micrófono", 14, 10]
    ]

    generar_reporte_inventario(inventario)

# Punto de entrada del programa
if __name__ == "__main__":
    main()