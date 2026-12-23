# La curva acumulada y las marcas de los datos

¿Qué parte de las cuentas cuesta menos de 30 €? La curva acumulada lo dice directamente,
y el `rugplot` enseña los datos uno a uno debajo de la curva. La explicación paso a paso
está en la lección del curso.

El cuaderno `ecdf_rugplot.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 03-graficos-distribucion/02-ecdfplot-y-rugplot/ecdf_rugplot.ipynb > /dev/null
```
