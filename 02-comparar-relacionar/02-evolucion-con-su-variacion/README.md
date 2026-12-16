# Evolución con su variación

`evolucion.ipynb`: la media del gasto por pedido de cada mes con su banda, la
suma agregada antes de dibujar, los dos años en el mismo gráfico con `hue` y
la tabla equivocada (`ventas` en lugar de `pedidos`). Al ejecutarlo genera dos
figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout evolucion.ipynb > /dev/null
```