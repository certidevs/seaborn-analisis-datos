"""Práctica 1: la tabla de trabajo.

Seaborn dibuja la tabla que le das, así que el trabajo empieza antes de pintar.
Aquí construyes la tabla con una fila por pedido y la cruzas por categoría y
mes, y compruebas sus cifras.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-introduccion-instalacion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una tabla con una fila por pedido.

    Lee `ventas.csv` con la fecha como fecha y agrupa por `pedido_id` con `agg`:
    el total (`importe`, `sum`), el canal (`first`), la fecha (`first`), la
    categoría (`first`), la ciudad (`first`) y el número de productos
    (`producto`, `size`). Añade la columna `mes`, con el año y el mes como texto
    (`%Y-%m`).
    """
    raise NotImplementedError


def importe_por_categoria_mes(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por categoría y una columna por mes.

    Con `pivot_table`, sumando el importe y redondeando a euros enteros.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert isinstance(pedidos, pd.DataFrame), "tabla_pedidos tiene que devolver una tabla"
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"
    for columna in ["total", "canal", "fecha", "categoria", "ciudad", "lineas", "mes"]:
        assert columna in pedidos.columns, f"Falta la columna {columna}"
    assert pedidos["canal"].value_counts().to_dict() == {"Web": 3380, "App": 1765, "Tienda": 898}, (
        "El reparto por canal no cuadra"
    )
    assert round(pedidos["total"].sum(), 2) == round(pd.read_csv(DATOS / "ventas.csv")["importe"].sum(), 2), (
        "La suma de los pedidos no cuadra con la suma de las ventas"
    )

    cruza = importe_por_categoria_mes(pedidos)
    assert cruza.shape == (6, 24), f"La tabla debe tener 6 categorías por 24 meses, no {cruza.shape}"
    assert cruza.loc["Acampada", "2024-01"] == 515.0, (
        f"Acampada en enero de 2024 debe sumar 515 €, no {cruza.loc['Acampada', '2024-01']}"
    )
    assert round(cruza.values.sum()) == 866685, "El total de la tabla cruzada no cuadra"

    print("Práctica superada: la tabla de trabajo está lista")
