"""Práctica 1: el resumen mensual.

Antes de dibujar la evolución, los números. Aquí se agrupa por año y mes, se
resume con pandas y se comprueba contra lo que Seaborn dibujaría.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 07-integraciones-produccion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y la fecha."""
    raise NotImplementedError


def resumen_anio_mes(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una fila por año y mes, con los pedidos y la media.

    Con `groupby` y `agg`, con las columnas `pedidos` y `media`, redondeada a dos
    decimales, y el índice con las dos columnas.
    """
    raise NotImplementedError


def suma_por_mes(pedidos: pd.DataFrame) -> pd.Series:
    """Devuelve la suma del importe de cada mes, con la fecha de fin de mes.

    Agrupa por día y reagrupa con `resample` a final de mes.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"

    resumen = resumen_anio_mes(pedidos)
    assert resumen.shape == (24, 2), f"Deben ser 24 meses por 2 columnas, no {resumen.shape}"
    assert int(resumen.loc[(2024, 1), "pedidos"]) == 205, "Enero de 2024 tiene 205 pedidos"
    assert resumen.loc[(2024, 1), "media"] == 137.73, "La media de enero de 2024 no cuadra"

    mensual = suma_por_mes(pedidos)
    assert len(mensual) == 24, f"Deben ser 24 meses, no {len(mensual)}"
    assert round(mensual.iloc[0], 2) == 28235.46, "La suma de enero de 2024 no cuadra"
    assert mensual.idxmax().strftime("%Y-%m") == "2025-07", "El mes con más importe no cuadra"

    print("Práctica superada: el resumen mensual está listo para dibujar")
