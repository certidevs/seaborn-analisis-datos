"""Práctica 2: los límites del eje y la leyenda.

Un eje recortado se lee mal si no se sabe. Aquí se fija el rango del gráfico, se
comprueba lo que devuelve el propio eje y se ordena la leyenda.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 06-personalizacion/practicas/practica_2.py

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
    """Devuelve una fila por pedido, con el total, el canal y las líneas."""
    raise NotImplementedError


def dispersion_recortada(pedidos: pd.DataFrame, limite_x: float, limite_y: float):
    """Devuelve el `ax` de una dispersión del gasto según las líneas, por canal.

    Con los límites del eje horizontal hasta `limite_x` y el vertical hasta
    `limite_y`.
    """
    raise NotImplementedError


def etiquetas_de_la_leyenda(ax) -> list:
    """Devuelve los nombres de la leyenda, en orden alfabético."""
    raise NotImplementedError


def puntos_visibles(ax, pedidos: pd.DataFrame) -> int:
    """Devuelve cuántos puntos caen dentro de los límites del eje."""
    raise NotImplementedError


if __name__ == "__main__":
    sns.set_theme()
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    ax = dispersion_recortada(pedidos, limite_x=7, limite_y=400)
    assert ax.get_xlim() == (0.0, 7.0), f"El eje horizontal debe ir de 0 a 7: {ax.get_xlim()}"
    assert ax.get_ylim() == (0.0, 400.0), f"El eje vertical debe ir de 0 a 400: {ax.get_ylim()}"

    assert etiquetas_de_la_leyenda(ax) == ["App", "Tienda", "Web"], "La leyenda no está en orden"

    dentro = puntos_visibles(ax, pedidos)
    assert dentro < 6043, "El gráfico recortado no puede dibujar todos los puntos"
    assert dentro == int(((pedidos["lineas"] <= 7) & (pedidos["total"] <= 400)).sum()), (
        "Los puntos visibles no cuadran con la tabla"
    )

    plt.close("all")
    print("Práctica superada: los límites y la leyenda están comprobados")
