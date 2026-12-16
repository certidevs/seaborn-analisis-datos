# La tabla que espera Seaborn

`formato_largo.ipynb`: de la tabla ancha (una fila por canal y una columna por
mes) al formato largo con `melt`, una línea por canal con `hue` y el orden de
las categorías con `order`. Al ejecutarlo genera dos figuras en `salidas/`, en
la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout formato_largo.ipynb > /dev/null
```