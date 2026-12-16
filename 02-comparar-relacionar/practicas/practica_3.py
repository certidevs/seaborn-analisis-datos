"""Práctica 3: el mapa de diferencias, en números.

La lección de mapas de calor normaliza la tabla ciudad por categoría antes de
pintarla: cada fila suma 100 y cada celda resta la media de su categoría. Aquí
haces esa normalización y compruebas las tres cifras que titula el informe.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-comparar-relacionar/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def importe_miles() -> pd.DataFrame:
    """Devuelve una tabla con una fila por ciudad y una columna por categoría.

    Con el importe vendido en miles de euros (`pivot_table` con `aggfunc="sum"`
    y el resultado dividido entre 1000).
    """
    raise NotImplementedError


def proporcion(tabla: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la tabla en porcentaje: cada fila divide entre su suma.

    Multiplica por 100, de modo que cada fila suma 100.
    """
    raise NotImplementedError


def desviacion(proporcion: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la diferencia de cada celda respecto a la media de su categoría.

    Resta a cada celda la media de su columna (`sub` con `axis=1`): el cero
    indica lo normal y cada número son puntos porcentuales.
    """
    raise NotImplementedError


if __name__ == "__main__":
    tabla = importe_miles()
    assert tabla.shape == (10, 6), f"La tabla debe ser de 10 ciudades por 6 categorías, no {tabla.shape}"

    parte = proporcion(tabla)
    assert round(parte.sum(axis=1).sum(), 0) == 1000, "Cada fila suma 100 y hay 10 ciudades"

    desviaciones = desviacion(parte)
    assert round(desviaciones.loc["Zaragoza", "Ropa"], 1) == 3.6, "Zaragoza vende 3,6 puntos más de Ropa que la media"
    assert round(desviaciones.loc["Málaga", "Ropa"], 1) == -4.8, "Málaga vende 4,8 puntos menos de Ropa"
    assert round(desviaciones.loc["A Coruña", "Acampada"], 1) == -6.4, "A Coruña vende 6,4 puntos menos de Acampada"

    print("Práctica superada: el mapa de diferencias está calculado")