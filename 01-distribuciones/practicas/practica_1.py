"""Práctica 1: la tabla de pedidos.

Seaborn trabaja mejor con una fila por observación. La lección de la primera
exploración convierte las ventas en una tabla con una fila por pedido. Aquí
haces esa conversión tú y compruebas sus cifras.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-distribuciones/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una tabla con una fila por pedido.

    Lee `ventas.csv` con la fecha como fecha, marca `con_descuento` (descuento
    mayor que cero) y agrupa por `pedido_id` con `agg`: el total (`importe`,
    `sum`), el canal (`first`), la fecha (`first`), el número de líneas
    (`producto`, `size`) y el descuento medio (`descuento`, `mean`). Añade
    también la columna `mes`, con el año y el mes como texto (`%Y-%m`).
    """
    raise NotImplementedError


def resumen_por_canal(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por canal.

    Con el número de pedidos, la media y la mediana del total, redondeada a
    dos decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    pedidos = tabla_pedidos()
    assert len(pedidos) == 6043, f"Hay 6.043 pedidos, no {len(pedidos)}"
    assert "mes" in pedidos.columns, "Falta la columna mes"

    resumen = resumen_por_canal(pedidos)
    assert resumen.loc["App", "pedidos"] == 1765, "La app tiene 1.765 pedidos"
    assert resumen.loc["Web", "pedidos"] == 3380, "La web tiene 3.380 pedidos"
    assert resumen.loc["App", "mediana"] == 115.1, f"La mediana de la app es 115,10, no {resumen.loc['App', 'mediana']}"
    assert resumen.loc["Web", "mediana"] == 113.39, f"La mediana de la web es 113,39, no {resumen.loc['Web', 'mediana']}"

    print("Práctica superada: la tabla de pedidos está lista para Seaborn")