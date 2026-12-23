"""Práctica 1: codificar una variable más.

En una dispersión caben más variables que en los dos ejes, y cada una se codifica
de una forma. Aquí se prepara la tabla, se resume por grupo y se compara con lo
que se ve en el gráfico.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-graficos-relacionales/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con la columna `situacion`.

    Agrupa las ventas por `pedido_id` con el total (`importe`, `sum`), el canal
    (`first`), la fecha (`first`), el número de productos (`producto`, `size`) y
    si lleva descuento (`descuento`, `max` de `descuento > 0`). Después añade
    `situacion`, con el texto "Con descuento" o "Sin descuento".
    """
    raise NotImplementedError


def resumen_situacion(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una fila por situación, con los pedidos, la media y las líneas.

    Con `groupby` y `agg`, la media y las líneas redondeadas a dos decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sns.set_theme()
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"
    assert set(pedidos["situacion"].unique()) == {"Con descuento", "Sin descuento"}, (
        "La columna situacion debe tener esos dos valores"
    )

    resumen = resumen_situacion(pedidos)
    assert round(resumen.loc["Con descuento", "pedidos"]) == 2261, "2.261 pedidos llevan descuento"
    assert round(resumen.loc["Sin descuento", "pedidos"]) == 3782, "3.782 pedidos no llevan descuento"
    assert resumen.loc["Con descuento", "media"] == 160.13, "La media con descuento no cuadra"
    assert resumen.loc["Sin descuento", "media"] == 133.43, "La media sin descuento no cuadra"
    assert resumen.loc["Con descuento", "lineas"] == 2.46, "Las líneas medias con descuento no cuadran"

    fig, ax = plt.subplots()
    sns.scatterplot(data=pedidos, x="lineas", y="total", hue="situacion", alpha=0.3, ax=ax)
    leyenda = ax.get_legend()
    textos = [texto.get_text() for texto in leyenda.texts]
    colores = [manija.get_color() for manija in leyenda.legend_handles]
    assert sorted(textos) == ["Con descuento", "Sin descuento"], f"La leyenda dice {textos}"
    assert colores[0] != colores[1], "Los dos grupos llevan el mismo color"
    plt.close(fig)

    print("Práctica superada: la variable extra está codificada")
