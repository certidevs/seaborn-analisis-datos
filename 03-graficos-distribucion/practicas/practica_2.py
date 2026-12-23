"""Práctica 2: leer la curva acumulada.

La curva acumulada responde "qué parte de los pedidos cuesta menos de X". Aquí se
calcula esa proporción a mano, se comprueba contra `quantile` y se mira qué pasa
con un percentil mal leído.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 03-graficos-distribucion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total."""
    raise NotImplementedError


def parte_por_debajo(pedidos: pd.DataFrame, importe: float) -> float:
    """Devuelve la proporción de pedidos que cuesta menos de `importe`.

    Un número entre cero y uno, redondeado a cuatro decimales.
    """
    raise NotImplementedError


def importe_desde_proporcion(pedidos: pd.DataFrame, proporcion: float) -> float:
    """Devuelve el importe por debajo del cual deja `proporcion` de los pedidos.

    Es leer la curva al revés: con `quantile`, redondeado a dos decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    assert parte_por_debajo(pedidos, 50.0) == 0.2361, "Baja de 50 € el 23,61 % de los pedidos"
    assert parte_por_debajo(pedidos, 200.0) == 0.7422, "Baja de 200 € el 74,22 % de los pedidos"

    assert importe_desde_proporcion(pedidos, 0.5) == 111.9, "La mediana no cuadra"
    assert importe_desde_proporcion(pedidos, 0.75) == 203.97, "El P75 no cuadra"
    assert importe_desde_proporcion(pedidos, 0.9) == 307.31, "El P90 no cuadra"

    print("Práctica superada: la curva acumulada se lee en los dos sentidos")
