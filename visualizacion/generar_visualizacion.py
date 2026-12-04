import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# 1. Cargar datos desde el Excel
df = pd.read_excel('turismo_clima_alicante_final.xlsx', sheet_name='Tabla_Unificada')

df['viajeros_totales'] = df['viajeros_nacionales'] + df['viajeros_extranjeros']
df['pernoctaciones_totales'] = df['pernoctaciones_nacionales'] + df['pernoctaciones_extranjeros']
df['fecha'] = pd.to_datetime(df['ano'].astype(str) + '-' + df['mes'].astype(str).str.zfill(2) + '-01')

# ==============================================================================
# VISUALIZACIÓN 1: EVOLUCIÓN HISTÓRICA Y ESTACIONALIDAD (3 SUBGRÁFICAS)
# ==============================================================================
fig = plt.figure(figsize=(13, 9))

# Subgráfica 1 (arriba): Evolución histórica 2005-2026
ax1 = plt.subplot2grid((2, 2), (0, 0), colspan=2)
df_serie = df.dropna(subset=['pernoctaciones_totales']).copy()
df_serie['media_movil_12m'] = df_serie['pernoctaciones_totales'].rolling(12).mean()

ax1.plot(df_serie['fecha'], df_serie['pernoctaciones_totales'] / 1000,
         color='steelblue', alpha=0.5, label='Pernoctaciones mensuales')
ax1.plot(df_serie['fecha'], df_serie['media_movil_12m'] / 1000,
         color='navy', linewidth=2, label='Media móvil (12 meses)')

ax1.axvline(pd.Timestamp('2008-09-01'), color='orange', linestyle='--', linewidth=1.5, label='Crisis 2008')
ax1.axvline(pd.Timestamp('2020-03-01'), color='red', linestyle='--', linewidth=1.5, label='Pandemia COVID-19 (2020)')

ax1.set_title('Evolución de las pernoctaciones hoteleras en Alicante (2005–2026)', fontsize=12)
ax1.set_xlabel('Año')
ax1.set_ylabel('Pernoctaciones (miles)')
ax1.xaxis.set_major_locator(mdates.YearLocator(2))
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
ax1.grid(True, linestyle=':', alpha=0.6)
ax1.legend(loc='upper left', fontsize=9)

# Subgráfica 2 (abajo izquierda): Estacionalidad mensual por procedencia y temperatura
ax2 = plt.subplot2grid((2, 2), (1, 0))
df_normal = df[~((df['ano'] == 2020) & (df['mes'].isin([4, 5, 6])))].dropna(subset=['viajeros_totales'])
mensual = df_normal.groupby('mes')[['viajeros_nacionales', 'viajeros_extranjeros', 'temperatura_media']].mean()

meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
x = np.arange(len(meses))

ax2.bar(x, mensual['viajeros_nacionales'] / 1000, label='Nacionales', color='#3498db')
ax2.bar(x, mensual['viajeros_extranjeros'] / 1000,
        bottom=mensual['viajeros_nacionales'] / 1000, label='Extranjeros', color='#2ecc71')

ax2_temp = ax2.twinx()
ax2_temp.plot(x, mensual['temperatura_media'], color='crimson', marker='o', linewidth=2, label='Temp. media (°C)')

ax2.set_title('Estacionalidad mensual: viajeros y temperatura', fontsize=11)
ax2.set_xticks(x)
ax2.set_xticklabels(meses)
ax2.set_ylabel('Viajeros medios (miles)')
ax2_temp.set_ylabel('Temperatura media (°C)', color='crimson')
ax2.set_ylim(0, 95)
ax2_temp.set_ylim(10, 30)
ax2.grid(True, axis='y', linestyle=':', alpha=0.6)

l1, lab1 = ax2.get_legend_handles_labels()
l2, lab2 = ax2_temp.get_legend_handles_labels()
ax2.legend(l1 + l2, lab1 + lab2, loc='upper left', fontsize=8.5)

# Subgráfica 3 (abajo derecha): Evolución del Coeficiente de Variación anual (2005-2025)
ax3 = plt.subplot2grid((2, 2), (1, 1))
df_anual = df[df['ano'] <= 2025].groupby('ano')['pernoctaciones_totales'].agg(['mean', 'std'])
df_anual['cv'] = (df_anual['std'] / df_anual['mean']) * 100

ax3.plot(df_anual.index, df_anual['cv'], marker='o', color='purple', linewidth=2)
ax3.set_title('Evolución del grado de estacionalidad (CV anual)', fontsize=11)
ax3.set_xlabel('Año')
ax3.set_ylabel('Coeficiente de variación (%)')
ax3.set_xticks(range(2005, 2026, 4))
ax3.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('visualizacion_1_evolucion_estacionalidad.png', dpi=200)
plt.close()

# ==============================================================================
# VISUALIZACIÓN 2: TEMPERATURA Y PRECIPITACIONES VS OCUPACIÓN (SIN APUNTES EXTRA)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2))

df_clima = df.dropna(subset=['grado_ocupacion_plazas', 'temperatura_media', 'precipitacion_total']).copy()
df_clima = df_clima[~((df_clima['ano'] == 2020) & (df_clima['mes'].isin([4, 5, 6])))]

# Subgráfica 2.1: Dispersión Temperatura vs Ocupación por temporada
colores = {'Invierno': '#3498db', 'Primavera': '#2ecc71', 'Verano': '#e74c3c', 'Otoño': '#f39c12'}
for temp, color in colores.items():
    datos_temp = df_clima[df_clima['temporada'] == temp]
    ax1.scatter(datos_temp['temperatura_media'], datos_temp['grado_ocupacion_plazas'],
                color=color, label=temp, alpha=0.75)

r_temp = df_clima['temperatura_media'].corr(df_clima['grado_ocupacion_plazas'])
m, b = np.polyfit(df_clima['temperatura_media'], df_clima['grado_ocupacion_plazas'], 1)
x_vals = np.linspace(df_clima['temperatura_media'].min(), df_clima['temperatura_media'].max(), 100)
ax1.plot(x_vals, m * x_vals + b, color='black', linestyle='--', label=f'Tendencia lineal (r = {r_temp:.2f})')

ax1.set_title('Temperatura media mensual vs. Ocupación hotelera', fontsize=11)
ax1.set_xlabel('Temperatura media mensual (°C)')
ax1.set_ylabel('Grado de ocupación por plazas (%)')
ax1.grid(True, linestyle=':', alpha=0.6)
ax1.legend(loc='lower right', fontsize=9)

# Subgráfica 2.2: Boxplot por régimen de precipitaciones
df_clima['tipo_lluvia'] = pd.cut(
    df_clima['precipitacion_total'],
    bins=[-1, 10, 40, 500],
    labels=['Seco (0-10 mm)', 'Moderado (10-40 mm)', 'Lluvioso (>40 mm)']
)

categorias = ['Seco (0-10 mm)', 'Moderado (10-40 mm)', 'Lluvioso (>40 mm)']
datos_caja = [df_clima[df_clima['tipo_lluvia'] == c]['grado_ocupacion_plazas'] for c in categorias]

r_lluvia = df_clima['precipitacion_total'].corr(df_clima['grado_ocupacion_plazas'])
ax2.boxplot(datos_caja, tick_labels=categorias, patch_artist=True,
            boxprops=dict(facecolor='lightblue', color='navy'),
            medianprops=dict(color='darkred', linewidth=2))

ax2.set_title(f'Ocupación según precipitaciones mensuales (r = {r_lluvia:.2f})', fontsize=11)
ax2.set_ylabel('Grado de ocupación por plazas (%)')
ax2.grid(True, axis='y', linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('visualizacion_2_clima_ocupacion.png', dpi=200)
plt.close()

print("Visualizaciones generadas correctamente.")