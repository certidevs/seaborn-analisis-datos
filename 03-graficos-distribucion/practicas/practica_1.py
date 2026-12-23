"""Práctica 1: histogramas que se pueden comparar.

Un histograma de conteos aplasta a los grupos pequeños. Aquí se comprueban los
conteos por tramo y la proporción de pedidos por debajo de un importe, con los
números delante del gráfico.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 03-graficos-distribucion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y el canal."""
    raise NotImplementedError


def conteo_por_tramo(pedidos: pd.DataFrame, ancho: float = 50.0) -> list:
    """Devuelve el número de pedidos de cada tramo de `ancho` euros.

    Los tramos van de cero en adelante, del ancho pedido, con `np.histogram`.
    Seaborn, en cambio, empieza el primer tramo en el valor más pequeño si no le
    dices `binrange`, y por eso los conteos no coinciden con los del gráfico.
    """
    raise NotImplementedError


def parte_por_debajo(pedidos: pd.DataFrame, importe: float) -> dict:
    """Devuelve, por canal, la proporción de pedidos que cuesta menos de `importe`.

    Un valor por canal, redondeado a cuatro decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"
    assert {"total", "canal"} <= set(pedidos.columns), "Faltan columnas"

    tramos = conteo_por_tramo(pedidos)
    assert tramos[:4] == [1427, 1337, 993, 728], f"Los primeros tramos no cuadran: {tramos[:4]}"
    assert sum(tramos) == 6043, "Todos los pedidos tienen que caer en algún tramo"

    partes = parte_por_debajo(pedidos, 100.0)
    assert partes["Web"] == 0.4577, f"En la web baja del 100 € el 45,77 %, no {partes['Web']}"
    assert partes["App"] == 0.4419, "En la app baja del 100 € el 44,19 %"
    assert partes["Tienda"] == 0.4866, "En la tienda baja del 100 € el 48,66 %"

    print("Práctica superada: los histogramas se comparan con números")
