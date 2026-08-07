import pandas as pd
import plotly.graph_objects as go
import streamlit as st

df = pd.read_csv('C:/Users/brial/Triple10/Project_Sprint7/vehicles_us.csv')

# df.info()
# print(df['cylinders'].unique())
# print(df['model_year'].unique())
# print(df['is_4wd'].unique())

# Observamos que varias columnas tienen el tipo de dato erroneo asi que los modificamos. Por ahora omitiremos rellenar los valores nulos.
df['model_year'] = df['model_year'].astype('Int64')
df['cylinders'] = df['cylinders'].astype('Int64')
df['odometer'] = df['odometer'].astype('Int64')
df['is_4wd'] = df['is_4wd'].fillna(0).astype(bool)
# df.info()
# print(df.sample(5))

# Colocamos un encabezado para la aplicación Streamlit
st.header('Análisis sobre venta de coches en EEUU')

# Creamos un boton en la aplicación Streamlit para desplegar el histograma de dias que se tardaron en vender un auto
hist_button = st.button('Generar histograma')

# Lógica a ejecutar cuando se hace clic en el botón
if hist_button:
    # Escribir un mensaje en la aplicación
    st.write(
        'Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=df['days_listed'], nbinsx=30)])

    # Opcional: Puedes añadir un título al gráfico si lo deseas
    fig.update_layout(
        title_text='Distribución los dias que se publico un auto antes de venderse')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, width='stretch')


# Ahora creamos una casilla de verificación para decidir si queremos generar tambien un grafico de dispersion
build_scatterplot = st.checkbox('Construir un grafico de dispersion')

if build_scatterplot:  # si la casilla de verificación está seleccionada
    st.write('Construir un grafico de dispersion para el conjunto de datos de anuncios de venta de coches')
    # Crear un scatter plot utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de scatter
    fig = go.Figure(
        data=[go.Scatter(x=df['price'], y=df['model_year'], mode='markers')])

    # Opcional: Puedes añadir un título al gráfico si lo deseas
    fig.update_layout(
        title_text='Relación entre el precio y el año del modelo')

    # Mostrar el gráfico Plotly
    fig.show()
