"""Pruebas de informe_graficos.py."""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from informe_graficos import cifras, figuras, informe, tabla_pedidos  # noqa: E402


def ventas_de_ejemplo() -> pd.DataFrame:
    filas = []
    for pedido in range(1, 25):
        for canal, importe in [("Web", 100.0 + pedido), ("App", 50.0 + pedido)]:
            filas.append({
                "pedido_id": pedido if canal == "Web" else 1000 + pedido,
                "fecha": f"2024-{(pedido % 12) + 1:02d}-05",
                "canal": canal,
                "categoria": "Ropa",
                "importe": importe,
            })
    return pd.DataFrame(filas)


def test_la_tabla_se_queda_en_una_fila_por_pedido():
    pedidos = tabla_pedidos(ventas_de_ejemplo())
    assert len(pedidos) == 48
    assert pedidos["pedido_id"].is_unique


def test_las_cifras_salen_de_la_tabla():
    pedidos = tabla_pedidos(ventas_de_ejemplo())
    numero = cifras(pedidos)
    assert numero["pedidos"] == 48
    assert numero["importe"] == round(pedidos["total"].sum(), 2)
    assert numero["desde"] == "2024-01-05"


def test_las_figuras_se_escriben(tmp_path):
    pedidos = tabla_pedidos(ventas_de_ejemplo())
    escritos = figuras(pedidos, tmp_path / "figuras")
    assert len(escritos) == 3
    for ruta in escritos:
        assert ruta.exists(), f"No se ha escrito {ruta.name}"
        assert ruta.stat().st_size > 0


def test_el_informe_nombra_las_figuras(tmp_path):
    pedidos = tabla_pedidos(ventas_de_ejemplo())
    escritos = figuras(pedidos, tmp_path / "figuras")
    texto = informe(cifras(pedidos), escritos)
    assert "# Informe de ventas" in texto
    for ruta in escritos:
        assert ruta.name in texto
    assert texto.endswith("\n")
