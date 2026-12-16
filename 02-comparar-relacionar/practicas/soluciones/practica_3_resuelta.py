"""Solución de la práctica 3: el mapa de diferencias, en números."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def importe_miles() -> pd.DataFrame:
    """Devuelve una tabla con una fila por ciudad y una columna por categoría."""
    ventas = pd.read_csv(DATOS / "ventas.csv")
    return ventas.pivot_table(
        index="ciudad", columns="categoria", values="importe", aggfunc="sum"
    ) / 1000


def proporcion(tabla: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la tabla en porcentaje: cada fila divide entre su suma."""
    return tabla.div(tabla.sum(axis=1), axis=0) * 100


def desviacion(proporcion: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la diferencia de cada celda respecto a la media de su categoría."""
    return proporcion.sub(proporcion.mean(axis=0), axis=1)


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