"""Dibuja un informe de gráficos a partir de una tabla de ventas.

Es un esqueleto para llevarse a un proyecto propio: lee el CSV, prepara la tabla
de pedidos, dibuja un juego de figuras y escribe un informe con las cifras y la
lista de lo que ha dibujado.

Se ejecuta así, desde la carpeta del repositorio:

    uv run python herramientas/informe_graficos.py

Escribe las figuras en `salidas/informe/` y el informe en
`salidas/informe/informe.md`. Cambia lo que marca `# Cambia esto` y adapta el
resto a tus datos. Las pruebas están en `pruebas/`.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Cambia esto: dónde están tus datos y dónde guardas el resultado.
DATOS = Path(__file__).resolve().parents[1] / "datos"
SALIDAS = Path(__file__).resolve().parents[1] / "salidas" / "informe"
FICHERO = "ventas.csv"
CANALES = ["Web", "App", "Tienda"]


def tabla_pedidos(ventas: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una fila por pedido, con el total, el canal y la fecha."""
    ventas = ventas.copy()
    ventas["fecha"] = pd.to_datetime(ventas["fecha"])
    return ventas.groupby("pedido_id").agg(
        total=("importe", "sum"),
        canal=("canal", "first"),
        fecha=("fecha", "first"),
        categoria=("categoria", "first"),
    ).reset_index()


def cifras(pedidos: pd.DataFrame) -> dict:
    """Devuelve los números del informe, en un diccionario."""
    return {
        "pedidos": int(len(pedidos)),
        "importe": round(float(pedidos["total"].sum()), 2),
        "media": round(float(pedidos["total"].mean()), 2),
        "mediana": round(float(pedidos["total"].median()), 2),
        "desde": str(pedidos["fecha"].min().date()),
        "hasta": str(pedidos["fecha"].max().date()),
    }


def figuras(pedidos: pd.DataFrame, carpeta: Path) -> list:
    """Dibuja el juego de figuras y devuelve los ficheros escritos."""
    carpeta.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    escritos = []

    planes = [
        ("importe-por-canal.png", lambda ax: sns.barplot(data=pedidos, x="canal", y="total",
                                                         order=CANALES, errorbar=None, ax=ax)),
        ("distribucion-del-importe.png", lambda ax: sns.histplot(data=pedidos, x="total",
                                                                 binwidth=50, ax=ax)),
        ("importe-por-mes.png", lambda ax: sns.lineplot(
            data=pedidos.assign(mes=pedidos["fecha"].dt.strftime("%Y-%m")),
            x="mes", y="total", errorbar=None, ax=ax)),
    ]

    for nombre, dibujar in planes:
        fig, ax = plt.subplots(figsize=(8, 4.5))
        dibujar(ax)
        fig.tight_layout()
        ruta = carpeta / nombre
        fig.savefig(ruta, bbox_inches="tight")
        plt.close(fig)
        escritos.append(ruta)

    return escritos


def informe(cifras_tabla: dict, escritos: list) -> str:
    """Devuelve el informe en texto: las cifras y la lista de figuras."""
    lineas = [
        "# Informe de ventas",
        "",
        f"- Pedidos: {cifras_tabla['pedidos']:,}".replace(",", " "),
        f"- Importe: {cifras_tabla['importe']:,.2f} €".replace(",", " "),
        f"- Media por pedido: {cifras_tabla['media']} €",
        f"- Mediana por pedido: {cifras_tabla['mediana']} €",
        f"- Periodo: {cifras_tabla['desde']} a {cifras_tabla['hasta']}",
        "",
        "Figuras:",
    ]
    lineas.extend(f"- {ruta.name}" for ruta in escritos)
    return "\n".join(lineas) + "\n"


def main() -> int:
    """Lee el CSV, dibuja y escribe el informe."""
    ventas = pd.read_csv(DATOS / FICHERO, parse_dates=["fecha"])
    pedidos = tabla_pedidos(ventas)
    escritos = figuras(pedidos, SALIDAS)
    texto = informe(cifras(pedidos), escritos)
    (SALIDAS / "informe.md").write_text(texto, encoding="utf-8")
    print(f"{len(escritos)} figuras y un informe en {SALIDAS.relative_to(DATOS.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
