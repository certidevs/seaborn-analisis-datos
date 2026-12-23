"""Pruebas de validar_tabla.py."""

import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from validar_tabla import informe, revisar  # noqa: E402


def tabla_ok() -> pd.DataFrame:
    filas = []
    for pedido in range(1, 41):
        filas.append({"pedido_id": pedido, "canal": "Web" if pedido % 2 else "App",
                      "importe": float(pedido * 10)})
    return pd.DataFrame(filas)


def test_la_tabla_buena_no_da_avisos():
    assert revisar(tabla_ok(), clave="pedido_id") == []


def test_avisa_de_la_columna_que_falta():
    tabla = tabla_ok().drop(columns=["importe"])
    problemas = revisar(tabla, clave="pedido_id", numéricas=["importe"])
    assert any("Falta la columna" in problema for problema in problemas)
    tabla_texto = tabla_ok().astype({"importe": str})
    problemas = revisar(tabla_texto, clave="pedido_id", numéricas=["importe"])
    assert any("no es numérica" in problema for problema in problemas)


def test_avisa_de_las_filas_repetidas():
    tabla = pd.concat([tabla_ok(), tabla_ok().head(3)])
    problemas = revisar(tabla, clave="pedido_id")
    assert any("filas repetidas" in problema for problema in problemas)


def test_avisa_de_los_valores_que_faltan():
    tabla = tabla_ok()
    tabla.loc[0, "canal"] = None
    problemas = revisar(tabla, clave="pedido_id")
    assert any("valores que faltan" in problema for problema in problemas)


def test_avisa_de_la_clave_que_falta():
    problemas = revisar(tabla_ok(), clave="pedido")
    assert any("Falta la columna clave" in problema for problema in problemas)


def test_avisa_de_las_categorías_pequeñas():
    tabla = tabla_ok()
    tabla.loc[0, "canal"] = "Otro"
    problemas = revisar(tabla, clave="pedido_id")
    assert any("Otro" in problema for problema in problemas)


def test_el_informe_dice_cuántos_avisos_hay():
    texto = informe("ventas", ["Aviso uno", "Aviso dos"])
    assert "2 avisos" in texto
    assert "- Aviso uno" in texto


def test_el_informe_de_una_tabla_buena():
    texto = informe("ventas", [])
    assert "pasa las comprobaciones" in texto
    assert texto.endswith("\n")
