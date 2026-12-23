# Histogramas y curvas de densidad

¿Cómo se reparten los pedidos de la app, la web y la tienda? Son grupos de tamaño muy
distinto, y eso condiciona cómo se dibuja: tramos de 50 €, densidad con
`common_norm=False` y curvas cortadas con `cut=0`. La.

El cuaderno `histograma_densidad.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 03-graficos-distribucion/01-histogramas-y-densidad/histograma_densidad.ipynb > /dev/null
```
