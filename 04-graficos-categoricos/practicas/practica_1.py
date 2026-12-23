"""Práctica 1: las barras y sus alturas.

Una barra dibuja una media con su intervalo. Aquí se calculan las medias por
categoría y se comprueban contra las alturas que de verdad dibuja Seaborn.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 04-graficos-categoricos/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[2] / "datos"
ORDEN = ["Accesorios", "Ropa", "Mochilas", "Acampada", "Calzado", "Electrónica"]


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y la categoría."""
    raise NotImplementedError


def resumen_categoria(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una fila por categoría, con los pedidos, la media y la mediana.

    Redondeado a dos decimales, con las columnas `pedidos`, `media` y `mediana`.
    """
    raise NotImplementedError


def alturas_de_las_barras(pedidos: pd.DataFrame) -> list:
    """Devuelve la altura de cada barra del gráfico de medias, en el orden dado.

    Dibuja con `barplot`, `errorbar=None` y el `ORDEN` de esta tabla, y devuelve
    las alturas redondeadas a dos decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sns.set_theme()
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    resumen = resumen_categoria(pedidos)
    assert round(resumen.loc["Electrónica", "media"]) == 201, "La media de Electrónica no cuadra"
    assert resumen.loc["Accesorios", "mediana"] == 73.3, "La mediana de Accesorios no cuadra"
    assert int(resumen.loc["Ropa", "pedidos"]) == 1592, "Ropa tiene 1.592 pedidos"

    alturas = alturas_de_las_barras(pedidos)
    assert alturas == [108.89, 144.22, 141.0, 190.49, 198.49, 200.95], (
        f"Las alturas no cuadran: {alturas}"
    )
    assert alturas == resumen.loc[ORDEN, "media"].tolist(), "Las barras deben ser la media de cada categoría"

    plt.close("all")
    print("Práctica superada: las barras son la media de cada categoría")
