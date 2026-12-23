"""Una aplicación sencilla con Seaborn y Streamlit.

Esta carpeta no es una lección: es el ejemplo que acompaña a la lección de
integración con Jupyter y Streamlit. Necesita el grupo `aplicacion` instalado:

    uv sync --group aplicacion
    uv run streamlit run 07-integraciones-produccion/05-jupyter-streamlit/app.py

La aplicación lee los datos de Brújula, filtra por canal y categoría en la barra
lateral, dibuja el gráfico que se elija y escribe las cifras del subconjunto
filtrado.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"
sns.set_theme(style="whitegrid")


@st.cache_data
def cargar_pedidos() -> pd.DataFrame:
    """Lee las ventas y devuelve una fila por pedido."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id").agg(
        total=("importe", "sum"),
        canal=("canal", "first"),
        fecha=("fecha", "first"),
        categoria=("categoria", "first"),
        lineas=("producto", "size"),
    )


st.title("Importe de los pedidos de Brújula")
st.write("Filtra en la barra lateral y cambia el tipo de gráfico.")

pedidos = cargar_pedidos()

st.sidebar.header("Filtros")
canales = st.sidebar.multiselect(
    "Canal",
    options=sorted(pedidos["canal"].unique()),
    default=sorted(pedidos["canal"].unique()),
)
tipo_grafico = st.sidebar.selectbox("Tipo de gráfico", ["Cajas", "Violines", "Histograma"])

filtrados = pedidos[pedidos["canal"].isin(canales)]

if filtrados.empty:
    st.warning("No hay pedidos con esos filtros.")
    st.stop()

fig, ax = plt.subplots(figsize=(10, 5))
if tipo_grafico == "Cajas":
    sns.boxplot(data=filtrados, x="canal", y="total", ax=ax)
elif tipo_grafico == "Violines":
    sns.violinplot(data=filtrados, x="canal", y="total", inner="box", ax=ax)
else:
    sns.histplot(data=filtrados, x="total", hue="canal", multiple="layer", alpha=0.5, ax=ax)

ax.set_title(f"Importe por pedido: {tipo_grafico.lower()}")
ax.set_ylabel("Importe por pedido (€)")
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

st.subheader("Las cifras del subconjunto")
resumen = filtrados.groupby("canal")["total"].agg(["count", "mean", "median"]).round(2)
resumen.columns = ["pedidos", "media", "mediana"]
st.dataframe(resumen)
