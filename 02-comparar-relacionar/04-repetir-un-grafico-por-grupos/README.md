# Repetir un gráfico por grupos

`paneles.ipynb`: una cuadrícula por categoría con `relplot`, con la escala
compartida y con `facet_kws={"sharey": False}`, `catplot` y `displot` por
canal, `pairplot` y el error de combinar `row` con `col_wrap`. Al ejecutarlo
genera cuatro figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout paneles.ipynb > /dev/null
```