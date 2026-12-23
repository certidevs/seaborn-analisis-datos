"""Práctica 2: los puntos y la banda.

Una línea lleva una banda de incertidumbre y una dispersión lleva un punto por
observación. Aquí se comprueban las dos cosas contándolas en el gráfico, en vez
de fiarse de lo que parece.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-graficos-relacionales/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[2] / "datos"


def dispersion(pedidos: pd.DataFrame) -> object:
    """Devuelve el `ax` de una dispersión del gasto según los productos.

    Solo los pedidos de hasta cuatro productos, con `alpha=0.2` y el importe por
    pedido en el eje vertical.
    """
    raise NotImplementedError


def linea_mensual(pedidos: pd.DataFrame, banda: bool = True) -> object:
    """Devuelve el `ax` de la media del gasto por mes.

    Con `errorbar` por defecto cuando `banda` es verdadero y `errorbar=None`
    cuando es falso.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sns.set_theme()
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    pedidos = ventas.groupby("pedido_id").agg(
        total=("importe", "sum"), fecha=("fecha", "first"), lineas=("producto", "size")
    )
    pedidos["mes"] = pedidos["fecha"].dt.strftime("%Y-%m")

    ax = dispersion(pedidos)
    puntos = sum(len(coleccion.get_offsets()) for coleccion in ax.collections)
    assert puntos == 5891, f"Deben dibujarse 5.891 puntos, no {puntos}"

    con_banda = linea_mensual(pedidos, banda=True)
    sin_banda = linea_mensual(pedidos, banda=False)
    assert len(con_banda.collections) == 1, "La línea con banda dibuja un relleno"
    assert len(sin_banda.collections) == 0, "Con errorbar=None no debe quedar relleno"
    assert len(con_banda.lines) >= 1, "Falta la línea de la media"

    plt.close("all")

    print("Práctica superada: los puntos y la banda están contados")
