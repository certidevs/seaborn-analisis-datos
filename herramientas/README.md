# Herramientas

Dos piezas que no salen en ninguna lección, para llevarse a un proyecto propio.
Las dos se ejecutan tal cual y tienen sus pruebas.

| Fichero | Qué hace |
|---|---|
| `validar_tabla.py` | Comprueba una tabla antes de dibujarla y escribe un informe con los avisos |
| `informe_graficos.py` | Lee las ventas, dibuja un juego de figuras y escribe un informe con las cifras |

## Validar la tabla

Antes de pintar, conviene saber qué va a salir mal: una columna que falta, filas
repetidas de la clave, valores que faltan o categorías con dos casos.

```bash
uv run python herramientas/validar_tabla.py
uv run python herramientas/validar_tabla.py datos/exportacion_pedidos.csv
```

El informe se escribe en `salidas/`. Desde otro código se usa así:

```python
from pathlib import Path

import pandas as pd

from validar_tabla import informe, revisar

tabla = pd.read_csv(Path("datos") / "ventas.csv")
print(informe("ventas", revisar(tabla, clave="pedido_id", numéricas=["importe"])))
```

## El informe de figuras

`informe_graficos.py` es un esqueleto: lee `datos/ventas.csv`, prepara la tabla
con una fila por pedido, dibuja tres figuras y escribe `salidas/informe/`, con
el informe y las figuras dentro.

```bash
uv run python herramientas/informe_graficos.py
```

Cambia lo que marca `# Cambia esto` (los ficheros y las carpetas) y los canales
de la lista `CANALES`. Lo que conviene conservar:

- Leer de una carpeta y escribir en otra, para no mezclar datos y resultados.
- Los cálculos en funciones con nombre, para poder comprobarlos.
- El resultado escrito en fichero, no solo en pantalla.

## Las pruebas

```bash
uv sync --group pruebas
uv run pytest herramientas/pruebas
```

Las pruebas no necesitan los datos del curso: construyen tablas pequeñas dentro
de una carpeta temporal y comprueban las cifras y los ficheros que se escriben.
