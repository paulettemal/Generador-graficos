# Generador de gráficos - Percepción docente sobre IA generativa

## Descripción

Este script de Python genera automáticamente gráficos estadísticos profesionales a partir de datos de una encuesta sobre la percepción docente respecto a la Inteligencia Artificial Generativa en el ámbito educativo.

El código unificado procesa datos de un archivo Excel y genera tres tipos principales de visualizaciones:

1. **Gráficos individuales** (Preguntas 6-22): Gráficos de torta y barras para cada pregunta de la encuesta
2. **Gráfico comparativo**: Análisis de la paradoja entre utilidad percibida vs. preparación docente
3. **Gráfico de percepción estudiantil**: Visualización sobre el uso de IA para estudiantes

Todos los gráficos se guardan en la carpeta `graficos/`

## Requisitos

### Python

- Python 3.7 o superior

### Bibliotecas necesarias

```bash
pandas
matplotlib
numpy
seaborn
openpyxl
```

## Instalación

### 1. Instalar las dependencias

```bash
pip install pandas matplotlib numpy seaborn openpyxl
```

O si tienes un archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 2. Preparar los archivos

Asegúrate de tener la siguiente estructura de archivos:

```
📁 tu_proyecto/
├── comunitaria.py
└── c.xlsx
```

El archivo `c.xlsx` debe contener las columnas de la encuesta con los nombres exactos de las preguntas.

## ¿Cómo usar?

### Ejecución

1. Abre una terminal o línea de comandos
2. Navega hasta la carpeta donde está el script:
   ```bash
   cd ruta/a/tu_proyecto
   ```
3. Ejecuta el script:
   ```bash
   python comunitaria.py
   ```

## Salida del Programa

Al ejecutarse, el script:

1. Crea automáticamente una carpeta `graficos/`
2. Lee el archivo `c.xlsx`
3. Genera todos los gráficos
4. Muestra análisis estadísticos en consola
5. Muestra un mensaje de confirmación al finalizar

## Notas

- El script procesa automáticamente las codificaciones de caracteres especiales (tildes, eñes)
- Todos los gráficos se sobrescriben si ya existen
- El análisis estadístico se muestra en consola mientras se generan los gráficos
