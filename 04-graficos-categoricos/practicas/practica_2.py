"""Práctica 2: la caja, sus cuartiles y sus puntos.

La caja resume y los puntos enseñan. Aquí se comprueba que la mediana que dibuja
la caja es la que sale de pandas, y que el gráfico de puntos dibuja todos los
pedidos, sin perder ninguno.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 04-graficos-categoricos/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[2] / "datos"
CANALES = ["Web", "App", "Tienda"]


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y el canal."""
    raise NotImplementedError


def mediana_por_canal(pedidos: pd.DataFrame) -> dict:
    """Devuelve la mediana del importe por canal, redondeada a dos decimales."""
    raise NotImplementedError


def puntos_dibujados(pedidos: pd.DataFrame) -> int:
    """Devuelve cuántos puntos dibuja un gráfico de puntos por canal.

    Con `stripplot`, sin `jitter` y con el orden `CANALES`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sns.set_theme()
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    medianas = mediana_por_canal(pedidos)
    assert medianas == {"Web": 113.39, "App": 115.1, "Tienda": 106.36}, (
        f"Las medianas no cuadran: {medianas}"
    )

    assert puntos_dibujados(pedidos) == 6043, "El gráfico debe dibujar los 6.043 pedidos"

    plt.close("all")
    print("Práctica superada: la caja y los puntos dicen lo mismo")
