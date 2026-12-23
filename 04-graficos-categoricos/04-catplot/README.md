# `catplot`: cualquier gráfico categórico en paneles

`catplot` es la puerta de entrada a los gráficos categóricos y a la vez la cuadrícula:
cambias `kind` y eliges el gráfico, y `col` y `row` repiten el mismo gráfico por grupos.
La explicación paso a paso está en la.

El cuaderno `catplot.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-graficos-categoricos/04-catplot/catplot.ipynb > /dev/null
```
