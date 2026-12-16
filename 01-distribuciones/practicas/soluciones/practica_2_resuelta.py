"""Solución de la práctica 2: de ancho a largo."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def medianas_canal_mes(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la tabla ancha: una fila por canal, una columna por mes."""
    return pedidos.pivot_table(
        index="canal", columns="mes", values="total", aggfunc="median"
    ).round(2)


def a_largo(ancha: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la tabla ancha en formato largo."""
    return ancha.reset_index().melt(
        id_vars="canal", var_name="mes", value_name="mediana"
    )


if __name__ == "__main__":
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    pedidos = ventas.groupby("pedido_id").agg(
        total=("importe", "sum"),
        canal=("canal", "first"),
        fecha=("fecha", "first"),
    )
    pedidos["mes"] = pedidos["fecha"].dt.strftime("%Y-%m")

    ancha = medianas_canal_mes(pedidos)
    assert ancha.shape == (3, 24), f"La tabla ancha debe ser de 3 canales por 24 meses, no {ancha.shape}"
    assert ancha.loc["Tienda", "2024-02"] == 152.65, "La mediana de la tienda en febrero de 2024 no cuadra"

    larga = a_largo(ancha)
    assert larga.shape == (72, 3), f"La tabla larga debe tener 72 filas y 3 columnas, no {larga.shape}"
    assert list(larga.columns) == ["canal", "mes", "mediana"], "Las columnas deben ser canal, mes y mediana"

    tienda_febrero = larga.query("canal == 'Tienda' and mes == '2024-02'")["mediana"].iloc[0]
    assert tienda_febrero == 152.65, "El valor girado no cuadra con la tabla ancha"

    print("Práctica superada: la tabla está en el formato que espera Seaborn")