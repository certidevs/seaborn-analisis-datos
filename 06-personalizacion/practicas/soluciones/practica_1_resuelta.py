"""Solución de la práctica 1: paletas de colores."""

import seaborn as sns


def colores_de(paleta: str, n: int) -> list:
    """Devuelve los `n` colores de la paleta, en hexadecimal."""
    return sns.color_palette(paleta, n).as_hex()


def paleta_propia(colores: list) -> list:
    """Devuelve los colores que se pasan, en hexadecimal."""
    return sns.color_palette(colores).as_hex()


def en_gris(paleta: str, n: int) -> list:
    """Devuelve los colores de la paleta sin su color, en hexadecimal."""
    grises = [sns.desaturate(color, 0.0) for color in sns.color_palette(paleta, n)]
    return sns.color_palette(grises).as_hex()


if __name__ == "__main__":
    assert colores_de("colorblind", 4) == ["#0173b2", "#de8f05", "#029e73", "#d55e00"], (
        "La paleta colorblind no trae esos colores"
    )
    assert colores_de("Set2", 3) == ["#66c2a5", "#fc8d62", "#8da0cb"], "Set2 no trae esos colores"
    assert len(colores_de("tab10", 10)) == 10, "La paleta debe dar tantos colores como se pidan"

    propia = paleta_propia(["#2ecc71", "#3498db", "crimson"])
    assert propia == ["#2ecc71", "#3498db", "#dc143c"], f"Seaborn no ha convertido bien: {propia}"

    grises = en_gris("Set1", 4)
    assert len(grises) == 4, "Deben volver cuatro colores"
    assert len(set(grises)) < 4, "Sin color, dos colores de Set1 se vuelven iguales"
    assert all(gris[1:3] == gris[3:5] == gris[5:7] for gris in grises), "Un gris tiene las tres cifras iguales"

    print("Práctica superada: las paletas se piden y se comprueban")
