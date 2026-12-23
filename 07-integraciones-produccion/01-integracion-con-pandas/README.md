# Pandas antes de Seaborn

Seaborn dibuja lo que le das. Casi todo el trabajo útil se hace antes, con pandas:
agrupar, cruzar, girar de formato y filtrar. La explicación paso a paso está en la
lección del curso.

El cuaderno `integracion_pandas_avanzada.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 07-integraciones-produccion/01-integracion-con-pandas/integracion_pandas_avanzada.ipynb > /dev/null
```
