import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams
import seaborn as sns
import re
import os
import textwrap

rcParams['font.family'] = 'serif'
rcParams['font.serif'] = ['Times New Roman']
rcParams['font.size'] = 12
rcParams['axes.labelsize'] = 13
rcParams['axes.titlesize'] = 14
rcParams['xtick.labelsize'] = 11
rcParams['ytick.labelsize'] = 11
rcParams['legend.fontsize'] = 12
rcParams['figure.titlesize'] = 14
rcParams['axes.linewidth'] = 0.8
rcParams['grid.linewidth'] = 0.5
rcParams['lines.linewidth'] = 1.5

ieee_colors = ['#003f5c', '#58508d', '#bc5090', '#ff6361', '#ffa600', '#2f4b7c', '#665191', '#a05195', '#d45087', '#f95d6a']

ruta_completa = 'c.xlsx'
df = pd.read_excel(ruta_completa)

print(f"Total de respuestas: {len(df)}")

if not os.path.exists('graficos'):
    os.makedirs('graficos')

# ============================================================================

preguntas_analizar = [
    ('6. ¿Sabe qué es la Inteligencia Artificial (IA)? ', 'simple'),
    ('7. ¿Sabe qué es la IA Generativa? ', 'simple'),
    ('8. ¿Sabe qué es un "prompt" en el contexto de la IA Generativa?  ', 'simple'),
    ('9. ¿Ha redactado un "prompt" para interactuar con un modelo de IA como ChatGPT?  ', 'simple'),
    ('10. ¿Con qué frecuencia utiliza tecnologías relacionadas con IA (por ejemplo: chatbots, asistentes virtuales, traductores automáticos, filtros para fotos)?  ', 'frecuencia'),
    ('11. ¿Considera que tiene conocimientos básicos sobre cómo funciona la IA?', 'simple'),
    ('12. ¿Está familiarizado con las aplicaciones de IA en la educación?  ', 'simple'),
    ('13. ¿Qué tipo de aplicaciones de IA Generativa considera más útiles para docentes? (Puede elegir varias)  ', 'multiple'),
    ('14. ¿Utiliza herramientas basadas en IA Generativa para crear materiales educativos? ', 'simple'),
    ('15. ¿ Cuál(es) de las siguientes herramientas de IA ha utilizado? (Puede marcar varias)  ', 'multiple'),
    ('16. ¿Qué tanto cree que puede ayudarle la IA Generativa en sus actividades docentes y/o administrativas?  ', 'escala'),
    ('17. ¿Qué tan preparado/a se siente para integrar la IA en su enseñanza?  ', 'escala'),
    ('18. De los siguientes enunciados ¿En cuáles considera que la IA Generativa puede ofrecer un mayor aporte a los estudiantes?', 'multiple'),
    ('19. ¿Ha utilizado alguna herramienta de IA Generativa para evaluar el desempeño de los estudiantes?  ', 'simple'),
    ('20. ¿Le preocupa el posible uso indebido de la IA por parte de los estudiantes (por ejemplo, para hacer tareas)?  ', 'simple'),
    ('21. ¿Está de acuerdo con que los estudiantes aprendan a usar IA como parte de su educación formal?  ', 'simple'),
    ('22. ¿Conoce algún proyecto educativo que utilice IA?', 'simple'),
]

def dividir_titulo(texto, max_chars=80):
    texto = ' '.join(texto.split())
    lineas = textwrap.wrap(texto, width=max_chars)
    return '\n'.join(lineas)

def limpiar_texto(texto):
    """Limpia y acorta texto para mejor visualización"""
    if pd.isna(texto):
        return 'Sin respuesta'
    texto = str(texto).strip()
    if len(texto) > 50:
        texto = texto[:47] + '...'
    return texto

def crear_grafico_barras(data, titulo, num_pregunta):
    """Crea gráfico de barras horizontal al estilo IEEE - tamaño fijo"""
    titulo_multilinea = dividir_titulo(titulo)

    fig, ax = plt.subplots(figsize=(10, 7))
    
    data_sorted = data.sort_values(ascending=True)
    
    y_pos = np.arange(len(data_sorted))
    colores = [ieee_colors[i % len(ieee_colors)] for i in range(len(data_sorted))]
    
    bars = ax.barh(y_pos, data_sorted.values, color=colores, edgecolor='black', linewidth=0.5)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(data_sorted.index, fontsize=12)
    ax.set_xlabel('Número de respuestas', fontweight='bold', fontsize=13)
    ax.set_title(titulo_multilinea, fontweight='bold', pad=20, fontsize=14)

    for i, (bar, value) in enumerate(zip(bars, data_sorted.values)):
        width = bar.get_width()
        ax.text(width + 0.3, bar.get_y() + bar.get_height()/2, 
                f'{int(value)}', ha='left', va='center', fontsize=11, fontweight='bold')
    
    ax.grid(True, axis='x', alpha=0.3, linestyle='--', linewidth=0.5)
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    plt.tight_layout()
    plt.savefig(f'graficos/pregunta_{num_pregunta}.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Gráfico {num_pregunta} generado")

def crear_grafico_pie(data, titulo, num_pregunta):
    """Crea gráfico de torta al estilo IEEE - tamaño fijo con leyenda abajo"""
    titulo_multilinea = dividir_titulo(titulo)

    fig, ax = plt.subplots(figsize=(10, 7))
    
    total = data.sum()
    data_filtrado = data[data > 0]
    
    wedges, texts, autotexts = ax.pie(data_filtrado.values, 
                                        autopct='%1.1f%%',
                                        colors=ieee_colors[:len(data_filtrado)],
                                        startangle=90,
                                        textprops={'fontsize': 13, 'fontweight': 'bold'})
    
    for wedge in wedges:
        wedge.set_edgecolor('white')
        wedge.set_linewidth(2)

    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(13)
    
    ax.legend(wedges, data_filtrado.index,
              title="Categorías",
              loc="upper center",
              bbox_to_anchor=(0.5, -0.05),
              fontsize=12,
              title_fontsize=13,
              ncol=min(2, len(data_filtrado)),
              frameon=True,
              fancybox=True,
              shadow=True)
    
    ax.set_title(titulo_multilinea, fontweight='bold', pad=20, fontsize=14)
    
    plt.tight_layout()
    plt.savefig(f'graficos/pregunta_{num_pregunta}.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Gráfico {num_pregunta} generado")

def procesar_respuestas_multiples(serie, pregunta_num):
    """Procesa respuestas de selección múltiple"""
    todas_opciones = []
    
    for respuesta in serie.dropna():
        if pregunta_num == '13':
            respuesta_str = str(respuesta)
            respuesta_str = respuesta_str.replace('Creación de materiales visuales, como imágenes, audios y videos', 
                                                   'MATERIALES_VISUALES_TEMP')
            opciones = re.split(r'[,;\n]', respuesta_str)
        else:
            opciones = re.split(r'[,;\n]', str(respuesta))
            
        for opcion in opciones:
            opcion_limpia = opcion.strip()
            if opcion_limpia:
                if pregunta_num == '13' and opcion_limpia == 'MATERIALES_VISUALES_TEMP':
                    opcion_limpia = 'Creación de materiales visuales como imágenes, audios y videos'
                todas_opciones.append(opcion_limpia)
    
    conteo = pd.Series(todas_opciones).value_counts()
    return conteo

print("\n" + "="*80)
print("GENERANDO GRÁFICOS INDIVIDUALES (PREGUNTAS 6-22)")
print("="*80)

contador_grafico = 6

for pregunta, tipo in preguntas_analizar:
    print(f"\nProcesando: {pregunta[:50]}...")
    
    if pregunta not in df.columns:
        print(f"⚠ Pregunta no encontrada en el dataset")
        continue
    
    match = re.match(r'(\d+)\.', pregunta)
    num_pregunta = match.group(1) if match else str(contador_grafico)
    
    titulo = re.sub(r'^\d+\.\s*', '', pregunta.strip())
    
    try:
        if tipo == 'multiple':
            conteo = procesar_respuestas_multiples(df[pregunta], num_pregunta)
            if len(conteo) > 0:
                crear_grafico_barras(conteo, titulo, num_pregunta)
            
        else:
            conteo = df[pregunta].value_counts()
            
            if len(conteo) <= 6:
                crear_grafico_pie(conteo, titulo, num_pregunta)
            else:
                crear_grafico_barras(conteo, titulo, num_pregunta)
    
    except Exception as e:
        print(f"Error procesando pregunta {num_pregunta}: {str(e)}")
    
    contador_grafico += 1

# ============================================================================

print("\n" + "="*80)
print("GENERANDO GRÁFICO COMPARATIVO UTILIDAD VS PREPARACIÓN")
print("="*80)

col_utilidad = '16. ¿Qué tanto cree que puede ayudarle la IA Generativa en sus actividades docentes y/o administrativas?  '
col_preparacion = '17. ¿Qué tan preparado/a se siente para integrar la IA en su enseñanza?  '

mapeo_utilidad = {
    'Poco, no veo muchas aplicaciones de la IA en mi trabajo.': 1,
    'Moderadamente, podría ayudarme con algunas actividades.': 2,
    'Bastante, aunque algunas tareas aún requerirían de mi intervención.': 3,
    'Muchísimo, facilitaría todas mis tareas y mejoraría mi productividad.': 4
}

mapeo_preparacion = {
    'Nada preparado/a': 1,
    'Poco preparado/a': 2,
    'Neutral': 3,
    'Bien preparado/a': 4,
    'Muy preparado/a': 5 
}

etiquetas_utilidad = {
    'Poco, no veo muchas aplicaciones de la IA en mi trabajo.': 'Poco',
    'Moderadamente, podría ayudarme con algunas actividades.': 'Moderadamente',
    'Bastante, aunque algunas tareas aún requerirían de mi intervención.': 'Bastante',
    'Muchísimo, facilitaría todas mis tareas y mejoraría mi productividad.': 'Muchísimo'
}

etiquetas_preparacion = {
    'Nada preparado/a': 'Nada preparado',
    'Poco preparado/a': 'Poco preparado',
    'Neutral': 'Neutral',
    'Bien preparado/a': 'Bien preparado',
    'Muy preparado/a': 'Muy preparado'
}

conteo_utilidad = df[col_utilidad].value_counts()
conteo_preparacion = df[col_preparacion].value_counts()

utilidad_normalizado = {}
for respuesta, count in conteo_utilidad.items():
    etiqueta = etiquetas_utilidad.get(respuesta, respuesta)
    orden = mapeo_utilidad.get(respuesta, 0)
    utilidad_normalizado[etiqueta] = (count, orden)

preparacion_normalizado = {}
for respuesta, count in conteo_preparacion.items():
    etiqueta = etiquetas_preparacion.get(respuesta, respuesta)
    orden = mapeo_preparacion.get(respuesta, 0)
    preparacion_normalizado[etiqueta] = (count, orden)

categorias_utilidad_orden = ['Nada', 'Poco', 'Moderadamente', 'Bastante', 'Muchísimo']
categorias_preparacion_orden = ['Nada\npreparado', 'Poco\npreparado', 'Neutral', 'Bien\npreparado', 'Muy\npreparado']

utilidad_valores = []
for cat in categorias_utilidad_orden:
    if cat in utilidad_normalizado:
        utilidad_valores.append(utilidad_normalizado[cat][0])
    else:
        utilidad_valores.append(0)

preparacion_valores = []
for cat in ['Nada preparado', 'Poco preparado', 'Neutral', 'Bien preparado', 'Muy preparado']:
    if cat in preparacion_normalizado:
        preparacion_valores.append(preparacion_normalizado[cat][0])
    else:
        preparacion_valores.append(0)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

x1 = np.arange(len(categorias_utilidad_orden))
barras1 = ax1.bar(x1, utilidad_valores, 
                  color=ieee_colors[0], 
                  edgecolor='black', 
                  linewidth=0.8)

for i, (barra, valor) in enumerate(zip(barras1, utilidad_valores)):
    if valor > 0:
        ax1.text(barra.get_x() + barra.get_width()/2., barra.get_height(),
                f'{int(valor)}',
                ha='center', va='bottom', fontweight='bold', fontsize=11)

ax1.set_xlabel('Nivel de utilidad percibida', fontweight='bold', fontsize=13)
ax1.set_ylabel('Número de respuestas', fontweight='bold', fontsize=13)
ax1.set_title('Percepción de utilidad de la IA Generativa\nen actividades docentes',
             fontweight='bold', pad=20, fontsize=14)
ax1.set_xticks(x1)
ax1.set_xticklabels(categorias_utilidad_orden, fontsize=11)
ax1.grid(True, axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
ax1.set_axisbelow(True)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.set_ylim(0, max(max(utilidad_valores), max(preparacion_valores)) + 2)

x2 = np.arange(len(categorias_preparacion_orden))
barras2 = ax2.bar(x2, preparacion_valores, 
                  color=ieee_colors[2], 
                  edgecolor='black', 
                  linewidth=0.8)

for i, (barra, valor) in enumerate(zip(barras2, preparacion_valores)):
    if valor > 0:
        ax2.text(barra.get_x() + barra.get_width()/2., barra.get_height(),
                f'{int(valor)}',
                ha='center', va='bottom', fontweight='bold', fontsize=11)

ax2.set_xlabel('Nivel de preparación percibida', fontweight='bold', fontsize=13)
ax2.set_ylabel('Número de respuestas', fontweight='bold', fontsize=13)
ax2.set_title('Preparación percibida para integrar\nla IA en la enseñanza',
             fontweight='bold', pad=20, fontsize=14)
ax2.set_xticks(x2)
ax2.set_xticklabels(categorias_preparacion_orden, fontsize=11)
ax2.grid(True, axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
ax2.set_axisbelow(True)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.set_ylim(0, max(max(utilidad_valores), max(preparacion_valores)) + 2)

fig.suptitle('Comparativa: Percepción de utilidad vs. Preparación para integrar IA',
             fontweight='bold', fontsize=16, y=0.98)

plt.tight_layout()
plt.savefig('graficos/comparativa_utilidad_preparacion.png', dpi=300, bbox_inches='tight')
plt.close()
print("Gráfico comparativo generado: graficos/comparativa_utilidad_preparacion.png")

# ============================================================================

print("\n" + "="*80)
print("GENERANDO GRÁFICO PERCEPCIÓN IA ESTUDIANTES (P19-P22)")
print("="*80)

col_evaluacion = '19. ¿Ha utilizado alguna herramienta de IA Generativa para evaluar el desempeño de los estudiantes?  '
col_preocupacion = '20. ¿Le preocupa el posible uso indebido de la IA por parte de los estudiantes (por ejemplo, para hacer tareas)?  '
col_acuerdo = '21. ¿Está de acuerdo con que los estudiantes aprendan a usar IA como parte de su educación formal?  '
col_proyectos = '22. ¿Conoce algún proyecto educativo que utilice IA?'

conteo_evaluacion = df[col_evaluacion].value_counts()
conteo_preocupacion = df[col_preocupacion].value_counts()
conteo_acuerdo = df[col_acuerdo].value_counts()
conteo_proyectos = df[col_proyectos].value_counts()

total = len(df)

usan_evaluacion = conteo_evaluacion.get('Sí', 0) + conteo_evaluacion.get('Si', 0)
preocupados = conteo_preocupacion.get('Si', 0) + conteo_preocupacion.get('Sí', 0)
acuerdo_ensenar = conteo_acuerdo.get('Sí', 0) + conteo_acuerdo.get('Si', 0)
conocen_proyectos = conteo_proyectos.get('Si', 0) + conteo_proyectos.get('Sí', 0)

print(f"Han usado IA para evaluar: {usan_evaluacion}/{total} ({usan_evaluacion/total*100:.1f}%)")
print(f"Preocupados por mal uso: {preocupados}/{total} ({preocupados/total*100:.1f}%)")
print(f"Acuerdo con enseñar IA: {acuerdo_ensenar}/{total} ({acuerdo_ensenar/total*100:.1f}%)")
print(f"Conocen proyectos con IA: {conocen_proyectos}/{total} ({conocen_proyectos/total*100:.1f}%)")

fig, ax = plt.subplots(figsize=(12, 7))

categorias = [
    'Han usado IA\npara evaluar\nestudiantes',
    'Preocupados\npor uso\nindebido',
    'Acuerdo con\nenseñar IA\nformalmente',
    'Conocen\nproyectos\neducativos con IA'
]

valores_si = [usan_evaluacion, preocupados, acuerdo_ensenar, conocen_proyectos]
valores_no = [total - usan_evaluacion, total - preocupados, total - acuerdo_ensenar, total - conocen_proyectos]

x_positions = np.array([0, 1.5, 3.2, 3.8])
ancho = 0.35

bars1 = ax.bar(x_positions - ancho/2, valores_si, ancho, label='Sí', color=ieee_colors[0], edgecolor='black', linewidth=0.8)
bars2 = ax.bar(x_positions + ancho/2, valores_no, ancho, label='No', color=ieee_colors[3], edgecolor='black', linewidth=0.8)

for barra in list(bars1) + list(bars2):
    altura = barra.get_height()
    if altura > 0:
        porcentaje = altura / total * 100
        ax.text(barra.get_x() + barra.get_width()/2., altura, f'{int(altura)}\n({porcentaje:.0f}%)', ha='center', va='bottom', fontweight='bold', fontsize=10)

ax.set_ylabel('Número de docentes', fontweight='bold', fontsize=13)
ax.set_title('Percepción docente sobre integración de IA Generativa\nen el aprendizaje estudiantil', fontweight='bold', pad=20, fontsize=14)
ax.set_xticks(x_positions)
ax.set_xticklabels(categorias, fontsize=11)
ax.legend(loc='upper right', frameon=True, fancybox=True, shadow=True, fontsize=12)
ax.set_ylim(0, total + 2)
ax.grid(True, axis='y', alpha=0.3, linestyle='--', linewidth=0.5)
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.axhline(y=total, color='gray', linestyle='--', linewidth=1, alpha=0.5)
ax.text(x_positions[-1] + 0.3, total + 0.3, f'100% ({total} docentes)', fontsize=9, color='gray', ha='right')
ax.axvline(x=2.3, color='lightgray', linestyle=':', linewidth=1, alpha=0.5)

plt.tight_layout()
plt.savefig('graficos/percepcion_IA_estudiantes_p19_22_final.png', dpi=300, bbox_inches='tight')
plt.close()
print("Gráfico generado: graficos/percepcion_IA_estudiantes_p19_22_final.png")

# ============================================================================

print("\n" + "="*80)
print("✓ TODOS LOS GRÁFICOS HAN SIDO GENERADOS EXITOSAMENTE")
print("="*80)
print("Gráficos generados:")
print("  1. Gráficos individuales (preguntas 6-22)")
print("  2. Gráfico comparativo utilidad vs preparación (preguntas 16-17)")
print("  3. Gráfico percepción IA estudiantes (preguntas 19-22)")
print("="*80)
print(f"✓ Los gráficos se guardaron en la carpeta: {os.path.abspath('graficos')}")
print("="*80)
