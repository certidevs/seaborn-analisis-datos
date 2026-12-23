"""Práctica 2: los residuos de la recta.

El gráfico de residuos enseña lo que la recta no explica. Aquí se ajusta la recta
a mano, se calculan los residuos y se comprueban sus dos propiedades: suman cero
y su dispersión mide el error del modelo.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 05-regresion-matrices/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y las líneas."""
    raise NotImplementedError


def ajuste(pedidos: pd.DataFrame) -> tuple:
    """Devuelve la pendiente y la ordenada de la recta del gasto según las líneas.

    Con `polyfit` de grado uno, redondeadas a cuatro decimales.
    """
    raise NotImplementedError


def residuos(pedidos: pd.DataFrame) -> pd.Series:
    """Devuelve la diferencia entre el gasto de cada pedido y el que predice la recta.

    Con `polyval` y los coeficientes de `ajuste`.
    """
    raise NotImplementedError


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
