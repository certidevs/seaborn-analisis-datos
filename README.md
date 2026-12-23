# seaborn-analisis-datos

Código, datos y prácticas del curso **Seaborn** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), el repositorio
que acompaña al curso.

Aquí está el material de trabajo: el código completo de cada lección, ejecutable
de principio a fin, y varios extras para practicar. **No sustituye al curso**:
las explicaciones, los vídeos, las capturas y los retos evaluables están en el
campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y un editor con soporte de Python,
como VS Code con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en el editor y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque
son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Introducción, primera exploración y datos | 3 | [`01-introduccion-instalacion`](01-introduccion-instalacion/) |
| 2. Gráficos relacionales | 4 | [`02-graficos-relacionales`](02-graficos-relacionales/) |
| 3. Gráficos de distribución | 5 | [`03-graficos-distribucion`](03-graficos-distribucion/) |
| 4. Gráficos categóricos | 4 | [`04-graficos-categoricos`](04-graficos-categoricos/) |
| 5. Regresión y matrices | 4 | [`05-regresion-matrices`](05-regresion-matrices/) |
| 6. Personalización de los gráficos | 6 | [`06-personalizacion`](06-personalizacion/) |
| 7. Integraciones y producción | 5 | [`07-integraciones-produccion`](07-integraciones-produccion/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. Cada `README` dice qué hay y cómo se ejecuta.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Primera exploración en cinco gráficos | `01-introduccion-instalacion/02-analisis-primera-exploracion` | `primera_exploracion.ipynb` |
| Seaborn y Matplotlib, cada uno en su sitio | `01-introduccion-instalacion/04-seaborn-vs-matplotlib` | `seaborn_vs_matplotlib.ipynb` |
| Las estructuras de datos | `01-introduccion-instalacion/05-estructuras-datos` | `estructuras_datos.ipynb` |
| Dispersión: dos variables a la vez | `02-graficos-relacionales/01-scatterplot` | `dispersion.ipynb` |
| Evolución en el tiempo | `02-graficos-relacionales/02-lineplot` | `evolucion.ipynb` |
| Codificación visual: color, tamaño y forma | `02-graficos-relacionales/03-codificacion-hue-size-style` | `hue_size_style.ipynb` |
| Paneles con `relplot` | `02-graficos-relacionales/04-relplot` | `relplot.ipynb` |
| Histogramas y curvas de densidad | `03-graficos-distribucion/01-histogramas-y-densidad` | `histograma_densidad.ipynb` |
| La curva acumulada y las marcas de los datos | `03-graficos-distribucion/02-ecdfplot-y-rugplot` | `ecdf_rugplot.ipynb` |
| Dos variables a la vez: histograma y densidad en 2D | `03-graficos-distribucion/03-distribuciones-bivariantes` | `distribuciones_bivariantes.ipynb` |
| Distribuciones en paneles con `displot` | `03-graficos-distribucion/04-displot` | `displot.ipynb` |
| `jointplot` y `pairplot`: dos variables y el contexto | `03-graficos-distribucion/05-jointplot-y-pairplot` | `jointplot_pairplot.ipynb` |
| Ver cada observación: puntos y enjambres | `04-graficos-categoricos/01-stripplot-y-swarmplot` | `puntos_y_enjambres.ipynb` |
| Cajas, violines y cajas anchas | `04-graficos-categoricos/02-boxplot-violinplot-boxenplot` | `cajas_violines_boxen.ipynb` |
| Medias, conteos y puntos conectados | `04-graficos-categoricos/03-barplot-countplot-y-pointplot` | `barras_conteos_y_puntos.ipynb` |
| `catplot`: cualquier gráfico categórico en paneles | `04-graficos-categoricos/04-catplot` | `catplot.ipynb` |
| Regresión: la recta y su banda | `05-regresion-matrices/01-regplot-y-lmplot` | `regresion.ipynb` |
| Los residuos: mirar lo que la recta no explica | `05-regresion-matrices/02-residplot` | `residplot.ipynb` |
| Mapas de calor | `05-regresion-matrices/03-heatmap` | `mapas_de_calor.ipynb` |
| `clustermap`: el mapa de calor que ordena | `05-regresion-matrices/04-clustermap` | `clustermap.ipynb` |
| Paletas de colores | `06-personalizacion/01-paletas-de-colores` | `paletas_colores.ipynb` |
| Temas, estilos y contextos | `06-personalizacion/02-temas-y-estilos` | `temas_y_estilos.ipynb` |
| Títulos, etiquetas, leyenda y límites | `06-personalizacion/03-titulos-leyenda-y-limites` | `titulos_leyenda_y_limites.ipynb` |
| Ejes: crearlos, poner límites, escalas y formatos | `06-personalizacion/04-ejes` | `ejes.ipynb` |
| `FacetGrid`: la cuadrícula a mano | `06-personalizacion/05-facetgrid` | `facetgrid.ipynb` |
| `PairGrid` y `JointGrid`: la cuadrícula y el par a mano | `06-personalizacion/06-pairgrid-y-jointgrid` | `pairgrid_jointgrid.ipynb` |
| Pandas antes de Seaborn | `07-integraciones-produccion/01-integracion-con-pandas` | `integracion_pandas_avanzada.ipynb` |
| Componer varios gráficos en una figura | `07-integraciones-produccion/02-subplots-y-composicion` | `subplots_composicion.ipynb` |
| La interfaz declarativa `seaborn.objects` | `07-integraciones-produccion/03-interfaz-objects` | `objects_interface.ipynb` |
| Guardar y exportar figuras | `07-integraciones-produccion/04-guardar-y-exportar-figuras` | `exportar_figuras.ipynb` |
| Seaborn en Jupyter | `07-integraciones-produccion/05-jupyter-streamlit` | `app.py`, `jupyter_streamlit.ipynb` |

Cada módulo termina con su carpeta `practicas/`: dos prácticas nuevas, con el
enunciado al principio y las comprobaciones al final, y sus soluciones en
`soluciones/`.

Fuera de los módulos hay dos cosas más:

- [`chuleta.md`](chuleta.md): todas las funciones del curso en tabla. Cada fila
  se puede copiar y ejecutar con los datos del principio de la chuleta.
- [`herramientas/`](herramientas/): dos piezas para llevarse a
  un proyecto propio, un validador de tablas y un generador de informes con sus
  figuras, y sus pruebas.

## Cómo se ejecuta el código

Los cuadernos se abren en el editor y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-introduccion-instalacion/02-analisis-primera-exploracion/primera_exploracion.ipynb > /dev/null
```

Y las prácticas, desde la carpeta del repositorio:

```bash
uv run python 01-introduccion-instalacion/practicas/soluciones/practica_1_resuelta.py
```

Tres detalles antes de ejecutar:

- **Las rutas de los datos.** Aquí la carpeta `datos` está dos niveles arriba de
  cada lección, así que los cuadernos la buscan con `Path("../../datos")`. En tu
  proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Los cuadernos y las herramientas guardan sus
  figuras en `salidas/`, en la raíz del repositorio. Esos ficheros no están en el
  repositorio: `.gitignore` los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan un error típico: un
  nombre de columna sin comillas, una tabla ancha, un `row` con `col_wrap`. Aquí
  esos cuadernos se ejecutan enteros: el error se captura con `try` y `except`,
  se escribe su motivo y el cuaderno llega al final.

Las pruebas de las herramientas se ejecutan con:

```bash
uv sync --group pruebas
uv run pytest herramientas/pruebas
```

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos, ejecuta todos los cuadernos, todos los
scripts y las soluciones, pasa las pruebas y comprueba que las figuras se
generaron. Las prácticas, que se rellenan a mano, solo se comprueban de que
compilan.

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

Los cuadernos del curso también usan los conjuntos que trae Seaborn
(`tips`, `penguins`, `iris`), que se descargan la primera vez que se piden.

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final. Eso está en el campus, en
el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.
