import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Anuncios de coches en EE. UU.", page_icon="🚗", layout="wide")


@st.cache_data
def cargar_datos(ruta: str = "vehicles_us.csv") -> pd.DataFrame:
    """Lee el CSV y separa la marca del modelo (p. ej. 'ford f-150' -> 'ford')."""
    df = pd.read_csv(ruta)
    df["manufacturer"] = df["model"].str.split(" ").str[0]
    return df


car_data = cargar_datos()

# ---------------------------------------------------------------------------
# Encabezado
# ---------------------------------------------------------------------------
st.header("Cuadro de mandos: anuncios de venta de coches en EE. UU.")
st.write(
    "Explora el conjunto de datos de anuncios de coches usados. "
    "Marca las casillas o pulsa los botones para construir gráficos interactivos."
)

col1, col2, col3 = st.columns(3)
col1.metric("Anuncios", f"{len(car_data):,}")
col2.metric("Precio mediano", f"${car_data['price'].median():,.0f}")
col3.metric("Días medianos publicado", f"{car_data['days_listed'].median():.0f}")

with st.expander("Ver una muestra de los datos"):
    st.dataframe(car_data.head(100))

st.divider()

# ---------------------------------------------------------------------------
# Histograma (casilla de verificación)
# ---------------------------------------------------------------------------
st.subheader("Histograma")
build_histogram = st.checkbox("Construir un histograma")

if build_histogram:
    columna_hist = st.selectbox(
        "Columna para el histograma",
        ["odometer", "price", "model_year", "days_listed"],
        format_func=lambda c: {
            "odometer": "Odómetro (millas)",
            "price": "Precio (USD)",
            "model_year": "Año del modelo",
            "days_listed": "Días publicado",
        }[c],
    )
    st.write(f"Creación de un histograma para la columna **{columna_hist}**")
    fig_hist = px.histogram(car_data, x=columna_hist, nbins=60)
    fig_hist.update_layout(title_text=f"Distribución de {columna_hist}", yaxis_title="Número de anuncios")
    st.plotly_chart(fig_hist)

# ---------------------------------------------------------------------------
# Gráfico de dispersión (casilla de verificación)
# ---------------------------------------------------------------------------
st.subheader("Gráfico de dispersión")
build_scatter = st.checkbox("Construir un gráfico de dispersión")

if build_scatter:
    columna_x = st.selectbox(
        "Variable en el eje X (el eje Y es el precio)",
        ["odometer", "model_year", "days_listed"],
    )
    st.write(f"Creación de un gráfico de dispersión: **{columna_x}** vs. **price**")
    fig_scatter = px.scatter(
        car_data,
        x=columna_x,
        y="price",
        color="condition",
        opacity=0.5,
        hover_data=["model", "model_year", "type"],
    )
    fig_scatter.update_layout(title_text=f"Precio según {columna_x}")
    st.plotly_chart(fig_scatter)

st.divider()

# ---------------------------------------------------------------------------
# Botones (versión de las instrucciones)
# ---------------------------------------------------------------------------
st.subheader("Gráficos rápidos con botones")
boton_col1, boton_col2 = st.columns(2)
hist_button = boton_col1.button("Construir histograma del odómetro")
scatter_button = boton_col2.button("Construir dispersión odómetro vs. precio")

if hist_button:
    st.write("Creación de un histograma para el conjunto de datos de anuncios de venta de coches")
    fig = px.histogram(car_data, x="odometer", nbins=60)
    fig.update_layout(title_text="Distribución del odómetro")
    st.plotly_chart(fig)

if scatter_button:
    st.write("Creación de un gráfico de dispersión del odómetro frente al precio")
    fig = px.scatter(car_data, x="odometer", y="price", opacity=0.4)
    fig.update_layout(title_text="Odómetro vs. precio")
    st.plotly_chart(fig)

st.divider()

# ---------------------------------------------------------------------------
# Extra: tipos de vehículo por fabricante
# ---------------------------------------------------------------------------
st.subheader("Tipos de vehículo por fabricante")
fig_bar = px.histogram(car_data, x="manufacturer", color="type")
fig_bar.update_layout(xaxis_title="Fabricante", yaxis_title="Número de anuncios", xaxis={"categoryorder": "total descending"})
st.plotly_chart(fig_bar)
