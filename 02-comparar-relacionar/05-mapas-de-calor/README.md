# Mapas de calor y presentación final

`mapas_calor.ipynb`: ciudad por categoría en miles de euros, la diferencia en
puntos respecto a la media con paleta divergente, la matriz de correlaciones
con máscara y el informe con el título que dice la conclusión. Al ejecutarlo
genera cinco figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout mapas_calor.ipynb > /dev/null
```