"""Solución de la práctica 1: la tabla de pedidos."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def tabla_pedidos() -> pd.DataFrame:
    """Devuelve una tabla con una fila por pedido."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["con_descuento"] = ventas["descuento"] > 0
    pedidos = ventas.groupby("pedido_id").agg(
        total=("importe", "sum"),
        canal=("canal", "first"),
        fecha=("fecha", "first"),
        lineas=("producto", "size"),
        con_descuento=("con_descuento", "max"),
    )
    pedidos["mes"] = pedidos["fecha"].dt.strftime("%Y-%m")
    return pedidos


def resumen_por_canal(pedidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por canal."""
    resumen = pedidos.groupby("canal")["total"].agg(
        pedidos="count", media="mean", mediana="median"
    )
    return resumen.round(2)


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