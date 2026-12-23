"""Solución de la práctica 2: exportar la figura."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[3] / "datos"
SALIDAS = Path(__file__).resolve().parents[3] / "salidas"


def figura_importe(pedidos: pd.DataFrame):
    """Devuelve la figura con un histograma del importe por canal."""
    fig, ax = plt.subplots(figsize=(9, 4.5))
    sns.histplot(data=pedidos, x="total", hue="canal", bins=30, ax=ax)
    ax.set_title(f"Importe por pedido, en {len(pedidos)} pedidos")
    ax.set_xlabel("Importe por pedido (€)")
    fig.tight_layout()
    return fig


def exportar(fig, carpeta: Path, formatos: list = ("png", "pdf", "svg")) -> dict:
    """Guarda la figura en cada formato y devuelve el tamaño de cada fichero."""
    tamanos = {}
    for formato in formatos:
        fichero = carpeta / f"importe.{formato}"
        fig.savefig(fichero, bbox_inches="tight")
        tamanos[formato] = fichero.stat().st_size
    return tamanos


if __name__ == "__main__":
    sns.set_theme()
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    pedidos = ventas.groupby("pedido_id").agg(total=("importe", "sum"), canal=("canal", "first"))

    SALIDAS.mkdir(exist_ok=True)
    fig = figura_importe(pedidos)
    tamanos = exportar(fig, SALIDAS)
    plt.close(fig)

    assert set(tamanos) == {"png", "pdf", "svg"}, f"Deben volver tres formatos: {sorted(tamanos)}"
    for formato, bytes_ in tamanos.items():
        fichero = SALIDAS / f"importe.{formato}"
        assert fichero.exists(), f"No se ha creado {fichero.name}"
        assert bytes_ == fichero.stat().st_size, f"El tamaño devuelto no es el del fichero {formato}"
        assert bytes_ > 0, f"El fichero {formato} está vacío"

    svg = (SALIDAS / "importe.svg").read_text(encoding="utf-8")
    assert svg.startswith("<?xml"), "El SVG es un fichero de texto, con su cabecera XML"
    assert tamanos["png"] > 10_000, "El PNG pesa demasiado poco, no hay figura dentro"

    print("Práctica superada: la figura se exporta en los tres formatos")
