"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación
Problema 3: Reabastecimiento de inventario

Descripción:
Calcula la cantidad exacta que debe solicitarse para cada artículo,
según su stock actual y el stock mínimo requerido.
"""

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad necesaria para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(inventario):
    """Muestra el nombre de cada artículo y la cantidad que se debe pedir."""
    print("\nINFORME DE REABASTECIMIENTO")
    print("-" * 45)
    print(f'{"Artículo":<25}{"Cantidad a pedir":>18}')
    print("-" * 45)

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<25}{cantidad:>18}")


def main():
    # Matriz: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A001", "Arroz", 12, 20],
        ["A002", "Leche", 25, 15],
        ["A003", "Aceite", 4, 10],
        ["A004", "Atún", 8, 8],
        ["A005", "Pasta", 3, 12],
        ["A006", "Azúcar", 18, 20],
    ]

    mostrar_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
