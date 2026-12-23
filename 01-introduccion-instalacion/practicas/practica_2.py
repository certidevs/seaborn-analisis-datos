"""Práctica 2: el orden de las categorías y los que faltan.

Un gráfico sale en el orden en que aparecen los valores en la tabla, y los
valores que faltan se dibujan como si no existieran. Aquí se fija el orden a
mano y se comprueba cuántos pedidos no tienen valoración.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-introduccion-instalacion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def orden_por_importe(pedidos: pd.DataFrame) -> list:
    """Devuelve las categorías, de la que más vende a la que menos.

    Con `groupby`, la suma del importe por categoría y `sort_values`.
    """
    raise NotImplementedError


def pedidos_con_opinion(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve los pedidos con la columna `puntuacion`.

    Lee `opiniones.csv` y júntalo con los pedidos por `pedido_id`, conservando
    todos los pedidos (`how="left"`). Los que no tienen valoración se quedan
    con un valor que falta.
    """
    raise NotImplementedError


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
