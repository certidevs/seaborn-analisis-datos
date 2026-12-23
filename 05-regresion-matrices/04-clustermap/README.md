# `clustermap`: el mapa de calor que ordena

Un mapa de calor con las filas en el orden del fichero no enseña nada si el orden no
significa nada. `clustermap` ordena filas y columnas por su parecido y añade los
dendrogramas que dicen cuánto se parecen. La.

El cuaderno `clustermap.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 05-regresion-matrices/04-clustermap/clustermap.ipynb > /dev/null
```
