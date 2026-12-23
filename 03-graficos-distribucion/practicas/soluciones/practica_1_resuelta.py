"""Solución de la práctica 1: histogramas que se pueden comparar."""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y el canal."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(total=("importe", "sum"), canal=("canal", "first"))


def conteo_por_tramo(pedidos: pd.DataFrame, ancho: float = 50.0) -> list:
    """Devuelve el número de pedidos de cada tramo de `ancho` euros, desde cero."""
    conteos, _ = np.histogram(pedidos["total"], bins=np.arange(0, 1000 + ancho, ancho))
    return [int(conteo) for conteo in conteos]


def parte_por_debajo(pedidos: pd.DataFrame, importe: float) -> dict:
    """Devuelve, por canal, la proporción de pedidos que cuesta menos de `importe`."""
    partes = pedidos.groupby("canal")["total"].apply(lambda total: (total < importe).mean())
    return partes.round(4).to_dict()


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
