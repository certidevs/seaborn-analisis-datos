# Chuleta: las funciones de Seaborn

Cada fila se puede copiar y ejecutar tal cual, con los datos del principio
cargados. Cada función dibuja en un `ax` y lo devuelve, salvo las de figura
(`relplot`, `catplot`, `displot`, `pairplot`), que devuelven una cuadrícula.

## Antes de empezar

```python
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import seaborn.objects as so

sns.set_theme()

ventas = pd.read_csv(Path("datos") / "ventas.csv", parse_dates=["fecha"])
pedidos = ventas.groupby("pedido_id").agg(
    total=("importe", "sum"),
    canal=("canal", "first"),
    fecha=("fecha", "first"),
    categoria=("categoria", "first"),
    lineas=("producto", "size"),
)
pedidos["mes"] = pedidos["fecha"].dt.strftime("%Y-%m")
pedidos["anio"] = pedidos["fecha"].dt.year.astype(str)
pedidos["mes_num"] = pedidos["fecha"].dt.month

tips = sns.load_dataset("tips")
penguins = sns.load_dataset("penguins")
```

## Una variable numérica

| Qué quieres | Cómo se escribe |
|---|---|
| Histograma por tramos de dinero | `sns.histplot(data=pedidos, x="total", binwidth=50)` |
| Fijar de dónde a dónde van los tramos | `sns.histplot(data=pedidos, x="total", binrange=(0, 900))` |
| Número de tramos | `sns.histplot(data=pedidos, x="total", bins=20)` |
| Grupos de distinto tamaño | `sns.histplot(data=pedidos, x="total", hue="canal", stat="density", common_norm=False)` |
| Cada grupo al cien por cien | `sns.histplot(data=pedidos, x="total", hue="canal", stat="percent")` |
| Curva suave | `sns.kdeplot(data=pedidos, x="total")` |
| Que la curva no baje de cero | `sns.kdeplot(data=pedidos, x="total", cut=0)` |
| Más lisa o más detallada | `sns.kdeplot(data=pedidos, x="total", bw_adjust=2)` |
| Curva dentro del histograma | `sns.histplot(data=pedidos, x="total", kde=True, kde_kws={"cut": 0})` |
| Parte acumulada | `sns.ecdfplot(data=pedidos, x="total")` |
| La proporción que queda por encima | `sns.ecdfplot(data=pedidos, x="total", complementary=True)` |
| Marcas de los datos | `sns.rugplot(data=pedidos, x="total")` |
| Colas con miles de casos | `sns.boxenplot(data=pedidos, x="canal", y="total")` |
| Valores enteros, una barra por valor | `sns.histplot(data=pedidos, x="lineas", discrete=True)` |
| La densidad en el centro de un par | `sns.jointplot(data=pedidos, x="lineas", y="total", kind="kde")` |
| Celdas hexagonales con muchos puntos | `sns.jointplot(data=pedidos, x="lineas", y="total", kind="hex", gridsize=25)` |

## Dos variables

| Qué quieres | Cómo se escribe |
|---|---|
| Puntos, uno por observación | `sns.scatterplot(data=pedidos, x="lineas", y="total")` |
| Puntos pisados | `sns.scatterplot(data=pedidos, x="lineas", y="total", alpha=0.2)` |
| Un color por grupo | `sns.scatterplot(data=pedidos, x="lineas", y="total", hue="canal")` |
| Un tamaño por variable | `sns.scatterplot(data=pedidos, x="lineas", y="total", size="total", sizes=(20, 300))` |
| Una forma por grupo | `sns.scatterplot(data=tips, x="total_bill", y="tip", style="time", markers={"Lunch": "o", "Dinner": "s"})` |
| Bordes de los puntos | `sns.scatterplot(data=pedidos, x="lineas", y="total", edgecolor="white", linewidth=0.8)` |
| Dispersión y recta | `sns.regplot(data=pedidos, x="lineas", y="total")` |
| Solo la recta, sin puntos | `sns.regplot(data=pedidos, x="lineas", y="total", scatter=False)` |
| Curva en lugar de recta | `sns.regplot(data=pedidos, x="lineas", y="total", lowess=True)` |
| Parábola | `sns.regplot(data=pedidos, x="lineas", y="total", order=2)` |
| Nivel de la banda | `sns.regplot(data=pedidos, x="lineas", y="total", ci=50)` |
| Una recta por grupo | `sns.lmplot(data=pedidos, x="lineas", y="total", hue="canal")` |
| Los residuos del ajuste | `sns.residplot(data=pedidos, x="lineas", y="total")` |
| Histograma en dos dimensiones | `sns.histplot(data=tips, x="total_bill", y="tip", bins=20, cbar=True)` |
| Curvas de nivel | `sns.kdeplot(data=penguins, x="bill_length_mm", y="bill_depth_mm", fill=True)` |
| Cruzar todas las columnas | `sns.pairplot(penguins.dropna(), hue="species")` |
| Solo algunas columnas | `sns.pairplot(penguins, vars=["bill_length_mm", "body_mass_g"])` |
| Solo la mitad de abajo | `sns.pairplot(penguins, corner=True)` |

## Comparar grupos

| Qué quieres | Cómo se escribe |
|---|---|
| Media con su intervalo | `sns.barplot(data=pedidos, x="canal", y="total", seed=42)` |
| Otro estadístico | `sns.barplot(data=pedidos, x="canal", y="total", estimator="median")` |
| Sin banda | `sns.barplot(data=pedidos, x="canal", y="total", errorbar=None)` |
| La desviación típica | `sns.barplot(data=pedidos, x="canal", y="total", errorbar="sd")` |
| El error estándar | `sns.barplot(data=pedidos, x="canal", y="total", errorbar="se")` |
| Contar filas | `sns.countplot(data=pedidos, x="canal")` |
| El número encima de la barra | `ax.bar_label(ax.containers[0])` |
| Puntos unidos por línea | `sns.pointplot(data=pedidos, x="canal", y="total")` |
| Dos grupos lado a lado | `sns.barplot(data=pedidos, x="canal", y="total", hue="categoria")` |
| Caja y sus cuartiles | `sns.boxplot(data=pedidos, x="canal", y="total")` |
| Sin los casos extremos | `sns.boxplot(data=pedidos, x="canal", y="total", showfliers=False)` |
| La forma de cada grupo | `sns.violinplot(data=pedidos, x="canal", y="total", inner="box")` |
| Un punto por caso | `sns.stripplot(data=pedidos, x="canal", y="total", jitter=0.25, alpha=0.3)` |
| Que los puntos no se pisen | `sns.swarmplot(data=penguins.dropna(), x="species", y="body_mass_g", size=4)` |
| Caja y puntos juntos | `sns.stripplot(data=pedidos, x="canal", y="total", color="0.2", size=3, alpha=0.5)` |
| El orden de las categorías | `sns.barplot(data=pedidos, x="canal", y="total", order=["Web", "App", "Tienda"])` |
| El orden en la columna | `pedidos["canal"] = pd.Categorical(pedidos["canal"], categories=["Web", "App", "Tienda"], ordered=True)` |

## El tiempo y los paneles

Las filas de esta tabla trabajan sobre la cuadrícula `g` que se crea aquí:

```python
g = sns.relplot(data=pedidos, x="mes_num", y="total", col="canal", kind="line", errorbar=None)
```

| Qué quieres | Cómo se escribe |
|---|---|
| La media de cada mes | `sns.lineplot(data=pedidos, x="mes", y="total")` |
| Una línea por año | `sns.lineplot(data=pedidos, x="mes_num", y="total", hue="anio")` |
| Una línea por grupo, sin banda | `sns.lineplot(data=pedidos, x="mes_num", y="total", hue="canal", errorbar=None)` |
| Varias líneas por grupo | `sns.lineplot(data=pedidos, x="mes_num", y="total", hue="canal", units="anio", estimator=None)` |
| Con marcas en cada punto | `sns.lineplot(data=pedidos, x="mes_num", y="total", hue="canal", markers=True, dashes=False)` |
| Un panel por grupo | `sns.relplot(data=pedidos, x="mes_num", y="total", col="canal", kind="line")` |
| Filas de tres en tres | `sns.relplot(data=pedidos, x="mes_num", y="total", col="canal", col_wrap=3, kind="line")` |
| Escala propia en cada panel | `sns.relplot(data=pedidos, x="mes_num", y="total", col="canal", col_wrap=3, kind="line", facet_kws={"sharey": False})` |
| Dos direcciones | `sns.relplot(data=pedidos, x="mes_num", y="total", col="canal", row="anio", kind="line")` |
| Barras por panel | `sns.catplot(data=pedidos, kind="bar", x="canal", y="total", col="anio")` |
| Histogramas por panel | `sns.displot(data=pedidos, x="total", col="canal", kind="hist")` |
| Densidad por panel | `sns.displot(data=pedidos, x="total", col="canal", kind="kde", cut=0)` |
| Acumulada por panel | `sns.displot(data=pedidos, x="total", col="canal", kind="ecdf")` |
| El orden de los paneles | `sns.displot(data=pedidos, x="total", col="canal", col_order=["Web", "App", "Tienda"])` |
| Titular los paneles | `g.set_titles("{col_name}")` |
| Nombrar los ejes de la cuadrícula | `g.set_axis_labels("Mes", "Importe (€)")` |
| Recorrer los paneles | `for ax in g.axes.flat: ax.set_xticks(range(1, 13))` |
| La cuadrícula a mano | `sns.FacetGrid(tips, col="time").map_dataframe(sns.scatterplot, x="total_bill", y="tip")` |
| Tu función en cada panel | `sns.FacetGrid(penguins, col="species").map(dibujar, "bill_length_mm", "body_mass_g")` |
| Una referencia en todos los paneles | `g.refline(x=44, y=3000)` |

## Regresión, tablas y mapas

Las filas de esta tabla trabajan sobre las tablas que se preparan aquí:

```python
ancha = pedidos.pivot_table(index="canal", columns="mes", values="total", aggfunc="sum").round(0)
larga = ancha.reset_index().melt(id_vars="canal", var_name="mes", value_name="total")
tabla = pedidos.pivot_table(index="canal", columns="categoria", values="total", aggfunc="sum")
cruce = pd.crosstab(ventas["canal"], ventas["categoria"])
desviacion = tabla.div(tabla.sum(axis=1), axis=0) * 100
desviacion = desviacion.sub(desviacion.mean(axis=0), axis=1).round(1)
diario = pedidos.groupby("fecha", as_index=False)["total"].sum()
corr = pedidos[["total", "lineas"]].corr()
iris = sns.load_dataset("iris")
```

| Qué quieres | Cómo se escribe |
|---|---|
| La tabla cruzada | `pedidos.pivot_table(index="canal", columns="mes", values="total", aggfunc="sum")` |
| De ancho a largo | `ancha.reset_index().melt(id_vars="canal", var_name="mes", value_name="total")` |
| De largo a ancho | `larga.pivot(index="canal", columns="mes", values="total")` |
| El reparto por fila | `tabla.div(tabla.sum(axis=1), axis=0)` |
| Conteos por dos columnas | `pd.crosstab(ventas["canal"], ventas["categoria"])` |
| Resumir por grupo | `pedidos.groupby("canal")["total"].agg(["count", "mean", "median"])` |
| Filtrar con texto | `pedidos.query("lineas >= 2 and total > 100")` |
| Reagrupar por mes | `diario.set_index("fecha").resample("ME")["total"].sum()` |
| Columnas nuevas | `pedidos.assign(tramo=lambda t: pd.cut(t["total"], [0, 100, 1000]))` |
| Correlaciones | `pedidos[["total", "lineas"]].corr()` |
| Mapa de calor | `sns.heatmap(cruce, annot=True, fmt=".0f")` |
| El cero en el centro | `sns.heatmap(desviacion, cmap="RdBu_r", vmin=-7, vmax=7, center=0)` |
| Ocultar la mitad repetida | `np.triu(np.ones(corr.shape, dtype=bool))` |
| Mapa de calor ordenado | `sns.clustermap(corr, cmap="RdBu_r", z_score=1)` |
| No agrupar las filas | `sns.clustermap(corr, row_cluster=False)` |
| Una franja por fila | `sns.clustermap(iris.drop("species", axis=1), row_colors=iris["species"].map({"setosa": "#2ecc71", "versicolor": "#3498db", "virginica": "#e74c3c"}))` |

## Estilo

Las filas de esta tabla retocan la figura `ax` que se crea aquí:

```python
fig, ax = plt.subplots()
sns.scatterplot(data=pedidos, x="lineas", y="total", hue="canal", ax=ax)
handles, labels = ax.get_legend_handles_labels()


def dibujar(x, y, **kwargs):
    ax.scatter(x, y, **kwargs)
```

| Qué quieres | Cómo se escribe |
|---|---|
| Tema y tamaño de letra | `sns.set_theme(style="whitegrid", context="notebook")` |
| Solo la rejilla | `sns.set_style("whitegrid")` |
| Quitar los bordes | `sns.despine()` |
| Un parámetro suelto | `sns.set_theme(rc={"axes.grid": False})` |
| El estilo de un bloque | `with sns.axes_style("darkgrid"): sns.barplot(data=pedidos, x="canal", y="total")` |
| La paleta de todos | `sns.set_palette("deep")` |
| La paleta de un gráfico | `sns.barplot(data=pedidos, x="canal", y="total", hue="anio", palette="Set2")` |
| Colores propios | `sns.barplot(data=pedidos, x="canal", y="total", hue="anio", palette=["#2ecc71", "#3498db"])` |
| Ver una paleta | `sns.palplot(sns.color_palette("colorblind", 4))` |
| Rampa entre dos tonos | `sns.diverging_palette(220, 20, as_cmap=True)` |
| Título del recuadro | `ax.set_title("El importe se alarga a la derecha")` |
| Etiquetas de los ejes | `ax.set_xlabel("Importe (€)")` |
| Título de la figura | `fig.suptitle("Tres canales")` |
| Escribir en el gráfico | `ax.text(50, 5, "Aquí se junta la gente")` |
| Señalar un punto | `ax.annotate("La media", xy=(111, 111), xytext=(150, 60))` |
| Mover la leyenda | `ax.legend(loc="upper left")` |
| Leyenda fuera del gráfico | `sns.move_legend(ax, "upper left", bbox_to_anchor=(1.02, 1))` |
| Quitar la leyenda | `ax.get_legend().remove()` |
| Renombrar la leyenda | `ax.legend(handles=handles, labels=["Comida", "Cena"])` |
| Límites de los ejes | `ax.set_xlim(0, 60)` |
| Escala logarítmica | `ax.set_yscale("log")` |
| Formato de los números | `ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, pos: f"{x:,.0f}"))` |
| Girar las etiquetas | `ax.tick_params(axis="x", labelrotation=45)` |
| Una línea de referencia | `ax.axvline(111, color="red", linestyle="--")` |
| Ajustar los márgenes | `plt.tight_layout()` |

## Guardar y exportar

Las filas de esta tabla guardan la figura que se crea aquí:

```python
import io

fig, ax = plt.subplots()
sns.histplot(data=pedidos, x="total", ax=ax)
```

| Qué quieres | Cómo se escribe |
|---|---|
| Guardar la figura | `fig.savefig("grafico.png", bbox_inches="tight")` |
| Puntos por pulgada | `fig.savefig("grafico.png", dpi=300)` |
| Vectorial para un documento | `fig.savefig("grafico.pdf")` |
| Vectorial para la web | `fig.savefig("grafico.svg")` |
| Fondo transparente | `fig.savefig("grafico.png", transparent=True)` |
| Tamaño del gráfico | `fig, ax = plt.subplots(figsize=(14, 5))` |
| Varios recuadros | `fig, axes = plt.subplots(1, 3, figsize=(15, 4))` |
| Dibujar en un recuadro concreto | `sns.histplot(data=pedidos, x="total", ax=axes[0])` |
| Una cuadrícula | `g.savefig("paneles.png", dpi=200)` |
| Cerrar y liberar | `plt.close(fig)` |
| Pasar la figura a bytes | `fig.savefig(io.BytesIO(), format="png")` |

## La interfaz declarativa

| Qué quieres | Cómo se escribe |
|---|---|
| El primer gráfico | `so.Plot(tips, x="total_bill", y="tip").add(so.Dot()).show()` |
| Color y tamaño | `so.Plot(tips, x="total_bill", y="tip", color="time", pointsize="size").add(so.Dot())` |
| Puntos y tendencia | `so.Plot(tips, x="total_bill", y="tip").add(so.Dot()).add(so.Line(), so.PolyFit(order=1))` |
| Barras con la media | `so.Plot(tips, x="day", y="total_bill", color="sex").add(so.Bar(), so.Agg(), so.Dodge())` |
| Barras de error | `so.Plot(tips, x="day", y="total_bill").add(so.Range(), so.Est())` |
| Conteos | `so.Plot(tips, x="day", color="time").add(so.Bar(), so.Count(), so.Stack())` |
| Densidad | `so.Plot(penguins, x="flipper_length_mm", color="species").add(so.Area(), so.KDE())` |
| Separar los puntos | `so.Plot(tips, x="day", y="total_bill").add(so.Dot(), so.Jitter(width=0.3))` |
| Paneles | `so.Plot(penguins, x="bill_length_mm", y="bill_depth_mm", color="species").add(so.Dot()).facet("island")` |
| Las escalas | `so.Plot(penguins, x="bill_length_mm", y="body_mass_g", color="species").add(so.Dot()).scale(color=so.Nominal(values=["#2ecc71", "#3498db", "#e74c3c"]))` |
| Títulos | `so.Plot(tips, x="total_bill", y="tip").add(so.Dot()).label(title="Importe y propina")` |
| Guardar | `so.Plot(tips, x="total_bill", y="tip").add(so.Dot()).save("grafico.png")` |

## Errores que no fallan

| Señal | Qué ha pasado |
|---|---|
| Un hueco vacío en el eje | Un nombre de `order` está mal escrito |
| Una línea por cada mes | Le diste una tabla ancha a `lineplot` |
| La curva por debajo de cero | Falta `cut=0` en `kdeplot` |
| `row` con `col_wrap` | No se pueden combinar: la traza lo dice |
| `Could not interpret value` | La columna no está en esa tabla, o falta `data=` |
| La banda que no significa nada | `errorbar` sobre una tabla con una fila por grupo |
| Un gráfico vacío en un `ax` | Dibujaste en otro eje: falta `ax=ax` |
