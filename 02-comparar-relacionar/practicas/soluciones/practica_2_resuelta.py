"""Solución de la práctica 2: la unidad cambia la respuesta."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def ventas_por_dia() -> pd.DataFrame:
    """Devuelve una tabla con una fila por día."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    dias = ventas.groupby("fecha").agg(total=("importe", "sum"), pedidos=("pedido_id", "nunique"))
    dias["fin_de_semana"] = dias.index.day_of_week >= 5
    dias["tipo_dia"] = dias["fin_de_semana"].map({True: "Fin de semana", False: "Diario"})
    return dias


def media_por_tipo_dia(dias: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la media de ventas y de pedidos de cada tipo de día."""
    tabla = dias.groupby("tipo_dia")[["total", "pedidos"]].mean()
    tabla["por_pedido"] = tabla["total"] / tabla["pedidos"]
    return tabla.round(2)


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