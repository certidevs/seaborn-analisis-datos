"""Solución de la práctica 1: la tabla de trabajo."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una tabla con una fila por pedido."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(
        total=("importe", "sum"),
        canal=("canal", "first"),
        fecha=("fecha", "first"),
        categoria=("categoria", "first"),
        ciudad=("ciudad", "first"),
        lineas=("producto", "size"),
    ).assign(mes=lambda tabla: tabla["fecha"].dt.strftime("%Y-%m"))


def importe_por_categoria_mes(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por categoría y una columna por mes."""
    return pedidos.pivot_table(
        index="categoria", columns="mes", values="total", aggfunc="sum"
    ).round(0)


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
