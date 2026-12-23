# `PairGrid` y `JointGrid`: la cuadrícula y el par a mano

`pairplot` y `jointplot` ya vienen hechos. Con `PairGrid` y `JointGrid` se decide qué se
dibuja en cada casilla, y así se puede poner la correlación arriba y los puntos abajo.
La explicación paso a paso está en la.

El cuaderno `pairgrid_jointgrid.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 06-personalizacion/06-pairgrid-y-jointgrid/pairgrid_jointgrid.ipynb > /dev/null
```
