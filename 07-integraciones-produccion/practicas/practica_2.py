"""Práctica 2: exportar la figura.

Un gráfico que no se puede mandar no sirve. Aquí se guarda una misma figura en
tres formatos, se comprueba que existen y pesan, y se mira cuánto cambia el
tamaño con los puntos por pulgada.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 07-integraciones-produccion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDAS = Path(__file__).resolve().parents[3] / "salidas"


def figura_importe(pedidos: pd.DataFrame):
    """Devuelve la figura con un histograma del importe por canal.

    Con `histplot`, `hue` por canal y el título que diga cuántos pedidos hay.
    """
    raise NotImplementedError


def exportar(fig, carpeta: Path, formatos: list = ("png", "pdf", "svg")) -> dict:
    """Guarda la figura en cada formato y devuelve el tamaño de cada fichero.

    Un diccionario con el nombre del formato como clave y los bytes como valor.
    """
    raise NotImplementedError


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
