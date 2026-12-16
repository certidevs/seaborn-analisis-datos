# Cajas, violines y puntos

`cajas_violines.ipynb`: los dos montones de Electrónica, violines por
categoría ordenados por mediana, una muestra de 200 puntos, colas con
`boxenplot`, escala logarítmica y el `order` mal escrito. Al ejecutarlo genera
dos figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout cajas_violines.ipynb > /dev/null
```