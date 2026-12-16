# seaborn-analisis-datos

Código, datos y prácticas del curso **Seaborn para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos de cada lección,
ejecutables de principio a fin con los pedidos de Brújula, y varios extras
para practicar. **No sustituye al curso**: las explicaciones, las capturas y
los retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque
son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Distribuciones | 4 | [`01-distribuciones`](01-distribuciones/) |
| 2. Comparar y relacionar | 5 | [`02-comparar-relacionar`](02-comparar-relacionar/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el cuaderno de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Módulo 1. Distribuciones

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Primera exploración en cinco gráficos | `01-primera-exploracion-cinco-graficos` | `primera_exploracion.ipynb` |
| La tabla que espera Seaborn | `02-la-tabla-que-espera-seaborn` | `formato_largo.ipynb` |
| Histogramas y curvas de densidad | `03-histogramas-y-densidad` | `histogramas.ipynb` |
| Cajas, violines y puntos | `04-cajas-violines-y-puntos` | `cajas_violines.ipynb` |

### Módulo 2. Comparar y relacionar

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Comparar grupos con su margen | `01-comparar-grupos-con-su-margen` | `comparar_grupos.ipynb` |
| Evolución con su variación | `02-evolucion-con-su-variacion` | `evolucion.ipynb` |
| Relación entre dos variables | `03-relacion-entre-dos-variables` | `relaciones.ipynb` |
| Repetir un gráfico por grupos | `04-repetir-un-grafico-por-grupos` | `paneles.ipynb` |
| Mapas de calor y presentación final | `05-mapas-de-calor` | `mapas_calor.ipynb` |

Cada módulo termina con su carpeta `practicas/`: tres prácticas nuevas con
enunciado al principio y comprobaciones al final, y sus soluciones en
`soluciones/`. En la raíz hay un [`chuleta.md`](chuleta.md) con todas las
funciones de Seaborn del curso, en tabla.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-distribuciones/01-primera-exploracion-cinco-graficos/primera_exploracion.ipynb > /dev/null
```

Y las prácticas, desde su carpeta:

```bash
uv run python 01-distribuciones/practicas/soluciones/practica_1_resuelta.py
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Los cuadernos guardan sus figuras en
  `salidas/`, en la raíz del repositorio. Esos ficheros no están en el
  repositorio: `.gitignore` los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan un error típico: un
  nombre de columna sin comillas, una tabla ancha, un `order` mal escrito.
  Aquí esos cuadernos se ejecutan enteros: el error se captura con `try` y
  `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos y ejecuta todos los cuadernos y todos los
scripts del repositorio, y comprueba que las figuras se generaron. Las
prácticas, que se rellenan a mano, solo se comprueban de que compilan; lo que
se ejecuta es su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.