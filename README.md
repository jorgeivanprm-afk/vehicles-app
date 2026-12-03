# Cuadro de mandos de anuncios de venta de coches en EE. UU.

Aplicación web hecha con **Streamlit** y **Plotly** para explorar de forma interactiva un conjunto de datos de anuncios de coches usados en Estados Unidos (`vehicles_us.csv`, 51 525 anuncios).

🔗 **Aplicación desplegada en Render:** https://REEMPLAZA-CON-TU-APP.onrender.com

> Nota: la app está en el plan gratuito de Render, así que puede tardar unos segundos en "despertar" la primera vez que se abre.

## ¿Para qué sirve?

Permite a cualquier persona, sin escribir código, ver cómo se distribuyen los precios, el kilometraje y los años de los coches anunciados, y cómo se relacionan entre sí.

## Funcionalidades

- **Encabezado e indicadores** con el número de anuncios, el precio mediano y los días medianos que un anuncio permanece publicado.
- **Histograma** (casilla de verificación): elige la columna (odómetro, precio, año del modelo o días publicado) y construye su distribución.
- **Gráfico de dispersión** (casilla de verificación): compara el precio contra el odómetro, el año del modelo o los días publicado, coloreado por la condición del vehículo.
- **Botones** para construir rápidamente un histograma del odómetro y una dispersión odómetro vs. precio.
- **Gráfico de barras** con los tipos de vehículo por fabricante.
- Vista de una muestra de los datos en una tabla.

## Estructura del proyecto

```
├── app.py                  # Código de la aplicación web
├── vehicles_us.csv         # Conjunto de datos
├── requirements.txt        # Librerías necesarias
├── notebooks/
│   └── EDA.ipynb           # Análisis exploratorio de datos
├── .streamlit/
│   └── config.toml         # Configuración para el despliegue en Render
└── README.md
```

## Cómo ejecutarla en local

```bash
python3 -m venv vehicles_env
source vehicles_env/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Herramientas

Python, pandas, Plotly, Streamlit, Render y GitHub.
