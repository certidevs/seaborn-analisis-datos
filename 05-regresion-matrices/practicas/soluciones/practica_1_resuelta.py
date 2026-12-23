"""Solución de la práctica 1: la matriz de correlación y su mitad."""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total, las líneas y el descuento."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(
        total=("importe", "sum"),
        lineas=("producto", "size"),
        con_descuento=("descuento", lambda descuento: (descuento > 0).max()),
    )


def correlaciones(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la correlación entre el total, las líneas y el descuento."""
    return pedidos[["total", "lineas", "con_descuento"]].astype(float).corr().round(3)


def mascara_superior(matriz: pd.DataFrame) -> np.ndarray:
    """Devuelve una máscara con `True` en la mitad de arriba de la matriz."""
    return np.triu(np.ones(matriz.shape, dtype=bool))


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
