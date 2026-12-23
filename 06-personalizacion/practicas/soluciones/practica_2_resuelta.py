"""Solución de la práctica 2: los límites del eje y la leyenda."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[3] / "datos"
CANALES = ["Web", "App", "Tienda"]


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total, el canal y las líneas."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(
        total=("importe", "sum"), canal=("canal", "first"), lineas=("producto", "size")
    )


def dispersion_recortada(pedidos: pd.DataFrame, limite_x: float, limite_y: float):
    """Devuelve el `ax` de una dispersión del gasto según las líneas, por canal."""
    fig, ax = plt.subplots()
    sns.scatterplot(data=pedidos, x="lineas", y="total", hue="canal", alpha=0.3, ax=ax)
    ax.set_xlim(0, limite_x)
    ax.set_ylim(0, limite_y)
    return ax


def etiquetas_de_la_leyenda(ax) -> list:
    """Devuelve los nombres de la leyenda, en orden alfabético."""
    return sorted(texto.get_text() for texto in ax.get_legend().texts)


def puntos_visibles(ax, pedidos: pd.DataFrame) -> int:
    """Devuelve cuántos puntos caen dentro de los límites del eje."""
    x_min, x_max = ax.get_xlim()
    y_min, y_max = ax.get_ylim()
    dentro = pedidos[(pedidos["lineas"] >= x_min) & (pedidos["lineas"] <= x_max)]
    return int((dentro["total"] <= y_max).sum())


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
