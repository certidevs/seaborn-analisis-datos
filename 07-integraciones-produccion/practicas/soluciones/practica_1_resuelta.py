"""Solución de la práctica 1: el resumen mensual."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total y la fecha."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(total=("importe", "sum"), fecha=("fecha", "first"))


def resumen_anio_mes(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una fila por año y mes, con los pedidos y la media."""
    pedidos = pedidos.assign(anio=lambda tabla: tabla["fecha"].dt.year,
                             mes=lambda tabla: tabla["fecha"].dt.month)
    return pedidos.groupby(["anio", "mes"])["total"].agg(pedidos="count", media="mean").round(2)


def suma_por_mes(pedidos: pd.DataFrame) -> pd.Series:
    """Devuelve la suma del importe de cada mes, con la fecha de fin de mes."""
    diario = pedidos.groupby("fecha", as_index=False)["total"].sum()
    return diario.set_index("fecha").resample("ME")["total"].sum().round(2)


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
