# Histogramas y curvas de densidad

`histogramas.ipynb`: tramos de 50 €, histogramas por canal con `multiple`,
densidad con `common_norm=False`, curvas de `kdeplot` con `cut=0` y la parte
acumulada con `ecdfplot`. Al ejecutarlo genera cuatro figuras en `salidas/`,
en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout histogramas.ipynb > /dev/null
```