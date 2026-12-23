"""Solución de la práctica 2: los residuos de la recta."""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y las líneas."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(total=("importe", "sum"), lineas=("producto", "size"))


def ajuste(pedidos: pd.DataFrame) -> tuple:
    """Devuelve la pendiente y la ordenada de la recta del gasto según las líneas."""
    pendiente, ordenada = np.polyfit(pedidos["lineas"], pedidos["total"], 1)
    return round(float(pendiente), 4), round(float(ordenada), 4)


def residuos(pedidos: pd.DataFrame) -> pd.Series:
    """Devuelve la diferencia entre el gasto de cada pedido y el que predice la recta."""
    coeficientes = np.polyfit(pedidos["lineas"], pedidos["total"], 1)
    return pedidos["total"] - np.polyval(coeficientes, pedidos["lineas"])


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    pendiente, ordenada = ajuste(pedidos)
    assert pendiente == 69.156, f"La pendiente no cuadra: {pendiente}"
    assert ordenada == -1.2089, f"La ordenada no cuadra: {ordenada}"

    resid = residuos(pedidos)
    assert len(resid) == 6043, f"Hay que devolver un residuo por pedido, no {len(resid)}"
    assert abs(resid.sum()) < 1e-6, f"Los residuos deben sumar cero, suman {resid.sum()}"
    assert round(resid.std(ddof=2), 2) == 90.3, "La dispersión de los residuos no cuadra"
    assert (resid > 0).sum() == 2362, "2.362 pedidos quedan por encima de la recta"
    assert (resid < 0).sum() == 3681, "3.681 pedidos quedan por debajo de la recta"

    print("Práctica superada: los residuos cuadran con la recta")
