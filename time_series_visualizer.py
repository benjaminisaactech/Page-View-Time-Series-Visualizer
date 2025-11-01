import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Importar datos (parsear fechas y establecer el índice)
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    parse_dates=["date"],
    index_col="date"
)

# Limpiar datos (filtrar días atípicos)
df = df.loc[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


def draw_line_plot():
    # Dibujar gráfico de líneas
    fig, ax = plt.subplots(figsize=(16, 6)) # Tamaño ajustado para mejor legibilidad

    # Usar ax.plot() de Matplotlib directamente como piden las instrucciones
    ax.plot(df.index, df['value'], color='red', linewidth=1)

    # Establecer títulos y etiquetas
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    # Guardar imagen y devolver fig (no cambiar esta parte)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copiar y modificar datos para el gráfico de barras mensual
    df_bar = df.copy()
    
    # Extraer el año y el mes
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()

    # Agrupar por año y mes, calculando la media
    df_bar_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Ordenar las columnas de los meses en orden calendario
    month_order = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    df_bar_grouped = df_bar_grouped.reindex(columns=month_order)

    # Dibujar el gráfico de barras usando pandas.plot()
    # Esto maneja automáticamente los meses faltantes (como Jan-Apr 2016)
    ax = df_bar_grouped.plot(kind='bar', figsize=(12, 8))
    fig = ax.get_figure() # Obtener el objeto 'figure' desde 'ax'

    # Establecer etiquetas según las instrucciones
    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")
    
    # Configurar la leyenda
    ax.legend(title="Months", labels=month_order)
    
    # Asegurarse de que las etiquetas del eje X (años) estén horizontales
    plt.xticks(rotation=0, horizontalalignment='center')
    
    # Guardar imagen y devolver fig (no cambiar esta parte)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Preparar datos para los gráficos de caja (esta parte está hecha)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Orden de los meses
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    # Dibujar gráficos de caja (usando Seaborn)
    # Crear una figura con dos subplots uno al lado del otro
    fig, axes = plt.subplots(1, 2, figsize=(20, 8))

    # Gráfico de caja anual (Year-wise)
    sns.boxplot(data=df_box, x="year", y="value", ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Gráfico de caja mensual (Month-wise)
    sns.boxplot(data=df_box, x="month", y="value", order=month_order, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    # Guardar imagen y devolver fig (no cambiar esta parte)
    fig.savefig('box_plot.png')
    return fig