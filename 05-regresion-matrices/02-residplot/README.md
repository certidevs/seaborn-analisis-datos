# Los residuos: mirar lo que la recta no explica

Un gráfico de residuos dibuja la diferencia entre cada punto y la recta. Si la recta
sirve, los residuos se reparten al azar alrededor de cero; si hay un patrón, el modelo
no es el bueno. La explicación paso a paso está.

El cuaderno `residplot.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-regresion-matrices/02-residplot/residplot.ipynb > /dev/null
```
