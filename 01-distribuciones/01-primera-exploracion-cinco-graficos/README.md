# Primera exploración en cinco gráficos

`primera_exploracion.ipynb`: histograma, violín, línea, puntos y mapa de calor
de los pedidos de Brújula, con la tabla de pedidos preparada para Seaborn. Al
ejecutarlo genera dos figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout primera_exploracion.ipynb > /dev/null
```