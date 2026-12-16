"""Práctica 1: la media con su intervalo, a mano.

La lección de comparar grupos dibuja la media de cada canal con su intervalo
de confianza del 95 % por remuestreo. Aquí calculas ese intervalo con la
fórmula de siempre (la media más menos 1,96 veces el error típico) y lo
compruebas con los pedidos de Brújula.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-comparar-relacionar/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una tabla con una fila por pedido: el total y el canal."""
    raise NotImplementedError


def resumen_por_canal(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por canal.

    Con el número de pedidos, la media, la desviación típica y el error típico
    de la media (la desviación dividida entre la raíz del número de pedidos).
    """
    raise NotImplementedError


def intervalo_95(media: float, error_tipico: float) -> tuple[float, float]:
    """Devuelve la media menos y más 1,96 veces el error típico.

    Redondea los dos extremos a dos decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    resumen = resumen_por_canal(pedidos)
    assert round(resumen.loc["Web", "media"], 2) == 144.73, "La media de la web es 144,73"
    assert round(resumen.loc["App", "media"], 2) == 143.83, "La media de la app es 143,83"
    assert round(resumen.loc["Web", "error_tipico"], 2) == 2.02, "El error típico de la web es 2,02"

    bajo, alto = intervalo_95(resumen.loc["Web", "media"], resumen.loc["Web", "error_tipico"])
    assert (bajo, alto) == (140.78, 148.68), f"El intervalo de la web es (140,78, 148,68), no {(bajo, alto)}"

    # Los intervalos de la web y la app se pisan: los datos no dicen cuál gasta más
    bajo_app, alto_app = intervalo_95(resumen.loc["App", "media"], resumen.loc["App", "error_tipico"])
    assert bajo < alto_app and bajo_app < alto, "Los dos intervalos deben solaparse"

    print("Práctica superada: la diferencia entre web y app cabe en el margen")