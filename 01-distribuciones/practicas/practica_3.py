"""Práctica 3: dibujar y comprobar un histograma.

La lección de histogramas y densidad fija los tramos con `binwidth` y `binrange`.
Aquí dibujas tú el histograma del importe por pedido y compruebas que sus
barras salen con las cuentas que debe.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-distribuciones/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # permite ejecutar el script sin pantalla
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[2] / "datos"


def importe_por_pedido() -> pd.Series:
    """Devuelve el importe total de cada pedido, como Serie de pandas."""
    raise NotImplementedError


def histograma(importes: pd.Series, ancho: int = 50):
    """Devuelve la figura y los ejes del histograma de los importes.

    Con `sns.histplot`, tramos de `ancho` euros y `binrange=(0, 900)`, para
    que el primer tramo empiece en cero.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sns.set_theme()
    importes = importe_por_pedido()
    assert len(importes) == 6043, f"Hay 6.043 pedidos, no {len(importes)}"

    fig, ax = histograma(importes)
    assert len(ax.patches) == 18, f"De 0 a 900 en tramos de 50 hay 18 barras, no {len(ax.patches)}"
    assert ax.patches[0].get_height() == 1427, "El tramo de 0 a 50 € reúne 1.427 pedidos"

    plt.close(fig)
    print("Práctica superada: el histograma cuenta los pedidos de cada tramo")