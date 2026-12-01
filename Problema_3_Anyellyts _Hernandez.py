#========================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Curso: Fundamentos de Programación
# Nombre del estudiante: Anyellyts Hernández
# Grupo: 213022
# Fase 5 – Evaluación Final POA
# Problema 3: Reabastecimiento de inventario
#========================================================================

def inicializar_inventario():
    """
    Crea y retorna la matriz con la información del inventario.
    Formato por fila: [Código, Nombre del artículo, Stock actual, Stock mínimo]
    """
    inventario = [
        [101, "Arroz 1kg", 15, 20],
        [102, "Aceite 1L", 8, 15],
        [103, "Leche 1L", 25, 10],
        [104, "Azúcar 1kg", 5, 12],
        [105, "Café 500g", 18, 18]
    ]
    return inventario


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Aplica la regla de negocio:
    - Si el stock actual es menor al mínimo, pide la diferencia (mínimo - actual).
    - Si es mayor o igual, la cantidad a pedir es cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_reabastecimiento(inventario):
    """
    Recorre la matriz de inventario e imprime el reporte formateado.
    """
    print("\n=================================================================")
    print("        REPORTE DE REABASTECIMIENTO DE INVENTARIO DE BODEGA       ")
    print("=================================================================")
    print(f"{'CÓDIGO':<8} | {'ARTÍCULO':<15} | {'ACTUAL':<8} | {'MÍNIMO':<8} | {'A PEDIR':<8}")
    print("-" * 65)

    total_productos_pedir = 0

    # Recorrido de la matriz fila por fila
    for producto in inventario:
        codigo = producto[0]
        nombre = producto[1]
        stock_actual = producto[2]
        stock_minimo = producto[3]

        # Invocación de la función de cálculo
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        if cantidad_pedir > 0:
            total_productos_pedir += 1

        print(f"{codigo:<8} | {nombre:<15} | {stock_actual:<8} | {stock_minimo:<8} | {cantidad_pedir:<8}")

    print("-" * 65)
    print(f"Total de tipos de artículos a reabastecer: {total_productos_pedir}")
    print("=================================================================\n")


def main():
    """
    Función principal del programa.
    """
    # 1. Cargar la matriz de datos
    matriz_inventario = inicializar_inventario()

    # 2. Ejecutar y mostrar el reporte
    generar_reporte_reabastecimiento(matriz_inventario)


# Punto de entrada principal
if __name__ == "__main__":
    main()