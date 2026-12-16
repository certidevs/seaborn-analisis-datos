# Chuleta: las funciones de Seaborn

Cada función dibuja en un `ax` (con `ax=` eliges cuál y la función lo
devuelve), salvo las de cuadrícula (`relplot`, `catplot`, `displot`), que
devuelven una figura entera con varios recuadros.

## Una variable

| Qué | Función | Parámetros que importan |
|---|---|---|
| Histograma | `sns.histplot()` | `binwidth` en euros, `binrange=(0, 900)`, `hue` por grupo |
| Forma de cada grupo | `sns.violinplot()` | `inner="box"`, `order` con los nombres exactos |
| Curva suave | `sns.kdeplot()` | `cut=0` para no pasar de cero |
| Parte acumulada | `sns.ecdfplot()` | Qué parte baja de un importe |
| Colas con miles de casos | `sns.boxenplot()` | Cajas cada vez más estrechas |

## Dos variables

| Qué | Función | Parámetros que importan |
|---|---|---|
| Puntos | `sns.scatterplot()` | `alpha` para los puntos pisados |
| Puntos repartidos | `sns.stripplot()` | `jitter` para separar las columnas |
| Recta y banda | `sns.regplot()` | `scatter_kws` pasa opciones a los puntos |
| Puntos con histogramas al borde | `sns.jointplot()` | |

## Comparar grupos

| Qué | Función | Parámetros que importan |
|---|---|---|
| Media con intervalo del 95 % | `sns.barplot()` | `seed=42` fija el remuestreo |
| Conteos | `sns.countplot()` | `ax.bar_label(ax.containers[0])` escribe el número |
| Mediana en vez de media | `barplot(estimator="median")` | |
| Qué mide la línea | `errorbar=` | `"sd"` desviación típica; el intervalo de confianza se estrecha con más casos |

## El tiempo y los paneles

| Qué | Función | Parámetros que importan |
|---|---|---|
| Media por mes con banda | `sns.lineplot()` | `errorbar=None` si ya agregaste con pandas |
| Un color por grupo | `hue=` | Con el nombre de una columna, entre comillas |
| Un panel por categoría | `sns.relplot(col=..., col_wrap=3)` | `facet_kws={"sharey": False}` para escala propia |
| Barras por panel | `sns.catplot(kind="bar", col=...)` | |
| Histogramas por panel | `sns.displot(col=..., stat="percent")` | `common_norm=False`: cada panel suma 100 |
| Primer vistazo | `sns.pairplot()` | Pocas columnas numéricas |

## Tablas y mapas

| Qué | Cómo | Notas |
|---|---|---|
| Formato largo | `tabla.reset_index().melt(id_vars=..., var_name=..., value_name=...)` | Una fila por observación |
| Cruzar dos variables | `pivot_table(index=..., columns=..., values=..., aggfunc="sum")` | |
| Mapa de calor | `sns.heatmap()` | Necesita la tabla cruzada, no la larga |
| Diferencias | `heatmap(vmin=-7, vmax=7, cmap="RdBu_r")` | El cero cae en el centro de la paleta |
| Ocultar la mitad simétrica | `mask=np.triu(np.ones(corr.shape, dtype=bool))` | En matrices de correlación |

## Errores que no fallan

| Señal | Qué ha pasado |
|---|---|
| Un hueco vacío en el eje | Un nombre de `order` está mal escrito |
| Una línea por cada mes | Le diste una tabla ancha a `lineplot` |
| La curva por debajo de cero | Falta `cut=0` en `kdeplot` |
| `row` con `col_wrap` | No se pueden combinar: la traza lo dice |