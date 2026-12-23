"""Práctica 1: la matriz de correlación y su mitad.

Un mapa de calor de correlaciones pinta una matriz simétrica. Aquí se calcula la
correlación con pandas, se construye la máscara que oculta la mitad de arriba y
se comprueba que lo que se pinta es lo que se ha calculado.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 05-regresion-matrices/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total, las líneas y el descuento.

    Lee `ventas.csv` y agrupa por `pedido_id`: el total (`importe`, `sum`), el
    número de productos (`producto`, `size`) y si lleva descuento
    (`descuento`, con `max` de `descuento > 0`).
    """
    raise NotImplementedError


def correlaciones(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la correlación entre el total, las líneas y el descuento.

    El descuento como número (uno o cero), con `corr` y redondeada a tres
    decimales.
    """
    raise NotImplementedError


def mascara_superior(matriz: pd.DataFrame) -> np.ndarray:
    """Devuelve una máscara con `True` en la mitad de arriba de la matriz.

    Con `np.triu`, la diagonal queda dentro: también se oculta, porque es uno.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    corr = correlaciones(pedidos)
    assert list(corr.columns) == ["total", "lineas", "con_descuento"], f"Las columnas son {list(corr.columns)}"
    assert corr.loc["total", "lineas"] == 0.625, "La correlación entre total y líneas no cuadra"
    assert corr.loc["lineas", "con_descuento"] == 0.269, "La correlación entre líneas y descuento no cuadra"
    assert round(pedidos["con_descuento"].mean(), 4) == 0.3742, "El 37,42 % de los pedidos lleva descuento"

    mascara = mascara_superior(corr)
    assert mascara.shape == (3, 3), f"La máscara debe ser de 3 por 3, no {mascara.shape}"
    assert mascara.sum() == 6, "Arriba y la diagonal son 6 casillas de las 9"
    assert mascara.diagonal().all(), "La diagonal también se oculta, con la mitad de arriba"

    print("Práctica superada: la matriz y su máscara cuadran")
