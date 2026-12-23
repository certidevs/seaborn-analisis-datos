"""Solución de la práctica 2: el orden de las categorías y los que faltan."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def orden_por_importe(pedidos: pd.DataFrame) -> list:
    """Devuelve las categorías, de la que más vende a la que menos."""
    return (
        pedidos.groupby("categoria")["total"].sum().sort_values(ascending=False).index.tolist()
    )


def pedidos_con_opinion(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve los pedidos con la columna `puntuacion`."""
    opiniones = pd.read_csv(DATOS / "opiniones.csv")
    return pedidos.reset_index().merge(opiniones, on="pedido_id", how="left")


if __name__ == "__main__":
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    pedidos = ventas.groupby("pedido_id").agg(
        total=("importe", "sum"),
        fecha=("fecha", "first"),
        categoria=("categoria", "first"),
    )

    orden = orden_por_importe(pedidos)
    assert orden == ["Accesorios", "Ropa", "Mochilas", "Acampada", "Calzado", "Electrónica"], (
        f"El orden no cuadra: {orden}"
    )

    con_opinion = pedidos_con_opinion(pedidos)
    assert "puntuacion" in con_opinion.columns, "Falta la columna puntuacion"
    assert len(con_opinion) == 6043, f"Hay que conservar los 6.043 pedidos, no {len(con_opinion)}"
    assert int(con_opinion["puntuacion"].notna().sum()) == 1441, "1.441 pedidos tienen valoración"
    assert int(con_opinion["puntuacion"].isna().sum()) == 4602, "4.602 pedidos no la tienen"
    assert round(con_opinion["puntuacion"].mean(), 2) == 4.01, "La media de la puntuación no cuadra"

    print("Práctica superada: el orden y los que faltan están claros")
