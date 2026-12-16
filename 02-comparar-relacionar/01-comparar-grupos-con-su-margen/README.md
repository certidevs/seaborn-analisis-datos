# Comparar grupos con su margen

`comparar_grupos.ipynb`: la media por canal con su intervalo de confianza del
95 % (`barplot` con `seed=42`), la desviación típica con `errorbar="sd"`, el
conteo de pedidos y la comparación por día de la semana. Al ejecutarlo genera
dos figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout comparar_grupos.ipynb > /dev/null
```