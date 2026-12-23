# Evolución en el tiempo

¿Cambia el gasto por pedido a lo largo del año? `lineplot` dibuja la media de cada mes
con su banda, y la banda depende de `errorbar`. La explicación paso a paso está en la
lección del curso.

El cuaderno `evolucion.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-graficos-relacionales/02-lineplot/evolucion.ipynb > /dev/null
```
