"""Solución de la práctica 3: dibujar y comprobar un histograma."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # permite ejecutar el script sin pantalla
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[3] / "datos"


def importe_por_pedido() -> pd.Series:
    """Devuelve el importe total de cada pedido, como Serie de pandas."""
    ventas = pd.read_csv(DATOS / "ventas.csv")
    return ventas.groupby("pedido_id")["importe"].sum()


def histograma(importes: pd.Series, ancho: int = 50):
    """Devuelve la figura y los ejes del histograma de los importes."""
    pedidos = importes.to_frame("total")
    fig, ax = plt.subplots()
    sns.histplot(data=pedidos, x="total", binwidth=ancho, binrange=(0, 900), ax=ax)
    return fig, ax


if __name__ == "__main__":
    sns.set_theme()
    importes = importe_por_pedido()
    assert len(importes) == 6043, f"Hay 6.043 pedidos, no {len(importes)}"

    fig, ax = histograma(importes)
    assert len(ax.patches) == 18, f"De 0 a 900 en tramos de 50 hay 18 barras, no {len(ax.patches)}"
    assert ax.patches[0].get_height() == 1427, "El tramo de 0 a 50 € reúne 1.427 pedidos"

    plt.close(fig)
    print("Práctica superada: el histograma cuenta los pedidos de cada tramo")