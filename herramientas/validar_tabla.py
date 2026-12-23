"""Comprueba una tabla antes de dibujarla y escribe un informe.

Se ejecuta así, desde la carpeta del repositorio:

    uv run python herramientas/validar_tabla.py

El informe se escribe en `salidas/`, al lado de las figuras.

Y se puede usar desde otro código:

    from validar_tabla import revisar, informe

    problemas = revisar(tabla, clave="pedido_id")
    print(informe("ventas", problemas))

No dibuja nada: su trabajo es decir, antes de pintar, qué va a salir mal en el
gráfico. Las pruebas están en `pruebas/`.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

MINIMO_POR_CATEGORIA = 20
MAX_CATEGORIAS = 30
DATOS = Path(__file__).resolve().parents[1] / "datos"
SALIDAS = Path(__file__).resolve().parents[1] / "salidas"


def columnas_de_texto(tabla: pd.DataFrame) -> list:
    """Devuelve las columnas que no son numéricas, ni de verdad ni de fecha."""
    columnas = []
    for columna in tabla.columns:
        serie = tabla[columna]
        es_numero = pd.api.types.is_numeric_dtype(serie) or pd.api.types.is_bool_dtype(serie)
        es_fecha = pd.api.types.is_datetime64_any_dtype(serie)
        if not es_numero and not es_fecha:
            columnas.append(columna)
    return columnas


def revisar(tabla: pd.DataFrame, clave: str | None = None, numéricas: list | None = None) -> list:
    """Devuelve la lista de problemas de la tabla, en texto y en orden.

    Mira las columnas vacías, las filas repetidas de la clave, los valores que
    faltan, los nombres de columna con espacios y las categorías con muy pocos
    casos, que en un gráfico salen como una barra suelta. Solo se miran las
    categorías de las columnas con hasta 30 valores distintos: en una columna de
    productos, cada uno vende poco y el aviso no dice nada.
    """
    problemas = []

    for columna in tabla.columns:
        if columna != columna.strip() or "  " in str(columna):
            problemas.append(f"El nombre de la columna {columna!r} tiene espacios de sobra")

    if tabla.empty:
        problemas.append("La tabla no tiene ninguna fila")
        return problemas

    if clave is not None:
        if clave not in tabla.columns:
            problemas.append(f"Falta la columna clave {clave!r}")
        else:
            repetidas = int(tabla[clave].duplicated().sum())
            if repetidas:
                problemas.append(f"Hay {repetidas} filas repetidas de {clave}")

    faltantes = tabla.isna().sum()
    for columna, cantidad in faltantes[faltantes > 0].items():
        problemas.append(f"La columna {columna!r} tiene {cantidad} valores que faltan")

    for columna in numéricas or []:
        if columna not in tabla.columns:
            problemas.append(f"Falta la columna {columna!r}")
        elif not pd.api.types.is_numeric_dtype(tabla[columna]):
            problemas.append(f"La columna {columna!r} no es numérica: {tabla[columna].dtype}")

    for columna in columnas_de_texto(tabla):
        if tabla[columna].nunique() > MAX_CATEGORIAS:
            continue
        casos = tabla[columna].value_counts()
        raras = casos[casos < MINIMO_POR_CATEGORIA]
        for valor, cantidad in raras.items():
            problemas.append(
                f"En {columna!r}, el valor {valor!r} tiene {cantidad} casos: menos de {MINIMO_POR_CATEGORIA}"
            )

    return problemas


def informe(nombre: str, problemas: list) -> str:
    """Devuelve el informe en texto, con un titular y la lista de problemas."""
    lineas = [f"# Informe de {nombre}", ""]
    if not problemas:
        lineas.append("La tabla pasa las comprobaciones: se puede dibujar.")
        return "\n".join(lineas) + "\n"
    plural = "aviso" if len(problemas) == 1 else "avisos"
    lineas.append(f"La tabla no pasa las comprobaciones: {len(problemas)} {plural}.")
    lineas.append("")
    lineas.extend(f"- {problema}" for problema in problemas)
    return "\n".join(lineas) + "\n"


def main() -> int:
    """Lee un CSV y escribe su informe en la carpeta de resultados.

    Sin argumentos, coge `datos/ventas.csv`. Con uno, el fichero que se pase:

        uv run python herramientas/validar_tabla.py
        uv run python herramientas/validar_tabla.py datos/exportacion_pedidos.csv
    """
    ruta = Path(sys.argv[1]) if len(sys.argv) > 1 else DATOS / "ventas.csv"
    tabla = pd.read_csv(ruta)
    problemas = revisar(tabla, clave=tabla.columns[0], numéricas=["importe"])
    texto = informe(ruta.stem, problemas)
    SALIDAS.mkdir(parents=True, exist_ok=True)
    destino = SALIDAS / f"informe_{ruta.stem}.md"
    destino.write_text(texto, encoding="utf-8")
    plural = "aviso" if len(problemas) == 1 else "avisos"
    print(f"{len(problemas)} {plural}, escritos en {destino}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
