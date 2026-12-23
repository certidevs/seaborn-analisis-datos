# La interfaz declarativa `seaborn.objects`

`seaborn.objects` describe el gráfico por capas: los datos, qué se dibuja, cómo se
resume y cómo se separa. Cada capa se añade con `add` y el resultado se puede guardar
para seguir usándolo. La explicación paso a paso.

El cuaderno `objects_interface.ipynb` reproduce el código de la lección, de arriba abajo.

Para comprobarlo entero, desde la carpeta del repositorio:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 07-integraciones-produccion/03-interfaz-objects/objects_interface.ipynb > /dev/null
```
