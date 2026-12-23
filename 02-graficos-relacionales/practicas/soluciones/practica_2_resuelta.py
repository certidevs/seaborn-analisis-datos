"""Solución de la práctica 2: los puntos y la banda."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[3] / "datos"


def dispersion(pedidos: pd.DataFrame) -> object:
    """Devuelve el `ax` de una dispersión del gasto según los productos."""
    fig, ax = plt.subplots()
    sns.scatterplot(data=pedidos[pedidos["lineas"] <= 4], x="lineas", y="total", alpha=0.2, ax=ax)
    ax.set_ylabel("Gasto por pedido (€)")
    return ax


def linea_mensual(pedidos: pd.DataFrame, banda: bool = True) -> object:
    """Devuelve el `ax` de la media del gasto por mes."""
    fig, ax = plt.subplots()
    sns.lineplot(data=pedidos, x="mes", y="total", errorbar="ci" if banda else None, ax=ax)
    ax.set_ylabel("Gasto por pedido (€)")
    return ax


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
