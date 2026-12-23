# Regresión: la recta y su banda

¿Sube el gasto cuando el pedido lleva más productos? `regplot` dibuja los puntos, la
recta ajustada y una banda. `lmplot` hace lo mismo en una cuadrícula. La explicación
paso a paso está en la lección del curso.

El cuaderno `regresion.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-regresion-matrices/01-regplot-y-lmplot/regresion.ipynb > /dev/null
```
