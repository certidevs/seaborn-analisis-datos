"""Solución de la práctica 2: la caja, sus cuartiles y sus puntos."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[3] / "datos"
CANALES = ["Web", "App", "Tienda"]


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y el canal."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(total=("importe", "sum"), canal=("canal", "first"))


def mediana_por_canal(pedidos: pd.DataFrame) -> dict:
    """Devuelve la mediana del importe por canal, redondeada a dos decimales."""
    return pedidos.groupby("canal")["total"].median().round(2).to_dict()


def puntos_dibujados(pedidos: pd.DataFrame) -> int:
    """Devuelve cuántos puntos dibuja un gráfico de puntos por canal."""
    fig, ax = plt.subplots()
    sns.stripplot(data=pedidos, x="canal", y="total", order=CANALES, jitter=False, ax=ax)
    puntos = sum(len(coleccion.get_offsets()) for coleccion in ax.collections)
    plt.close(fig)
    return puntos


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
