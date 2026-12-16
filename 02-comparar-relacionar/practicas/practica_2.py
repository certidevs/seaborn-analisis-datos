"""Práctica 2: la unidad cambia la respuesta.

La lección de comparar grupos termina con dos preguntas: web frente a app, y
fin de semana frente a diario. La segunda solo se ve cuando la unidad es el
día. Aquí preparas las dos tablas y las comparas.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-comparar-relacionar/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def ventas_por_dia() -> pd.DataFrame:
    """Devuelve una tabla con una fila por día.

    Lee `ventas.csv` con la fecha como fecha, suma el importe de cada día
    (`total`), cuenta sus pedidos (`pedidos`) y añade dos columnas:
    `fin_de_semana` (True si el día es sábado o domingo) y `tipo_dia`
    ("Fin de semana" o "Diario").
    """
    raise NotImplementedError


def media_por_tipo_dia(dias: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la media de ventas y de pedidos de cada tipo de día.

    Con una fila por tipo y una columna `por_pedido` con la media de ventas
    dividida entre la media de pedidos. Redondea a dos decimales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    dias = ventas_por_dia()
    assert len(dias) == 731, f"Son 731 días, no {len(dias)}"
    assert dias["fin_de_semana"].sum() == 208, "Hay 208 días de fin de semana"

    tabla = media_por_tipo_dia(dias)
    assert round(tabla.loc["Diario", "total"], 2) == 1107.97, "Un día de diario vende 1.107,97 €"
    assert round(tabla.loc["Fin de semana", "total"], 2) == 1380.87, "Un día de fin de semana vende 1.380,87 €"
    assert round(tabla.loc["Diario", "por_pedido"], 2) == 142.38, "El gasto por pedido entre semana es 142,38 €"
    assert round(tabla.loc["Fin de semana", "por_pedido"], 2) == 145.58, "El gasto por pedido el fin de semana es 145,58 €"

    diferencia = tabla.loc["Fin de semana", "total"] - tabla.loc["Diario", "total"]
    assert round(diferencia, 2) == 272.9, f"La diferencia por día es 272,90 €, no {round(diferencia, 2)}"

    print("Práctica superada: por día se ve; por pedido, se pierde en el margen")