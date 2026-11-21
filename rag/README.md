# Nota en Claro · RAG sobre la PAU de Madrid (grupo 16)
1. Copiar la carpeta `grupo16_caso_3` a «Mi unidad» de Google Drive; los 20 PDF van en `rag/corpus/` (si faltan: `python rag/descargar_corpus.py`).
2. Abrir `rag/01_rag.ipynb` en Google Colab con GPU T4 (Entorno de ejecución → Cambiar tipo de entorno); sin GPU reproduce igual las cifras leyendo `rag/salidas/cache_generacion.json`. No necesita clave de API.
3. Entorno de ejecución → Ejecutar todas: rehace troceado, índice, evaluación y `rag/salidas/tablas.md` (semilla 42; respuestas del modelo en `rag/salidas/cache_generacion.json`).
4. Pregunta nueva, en la última celda: `preguntar('¿…?')` (sistema final: Qwen2.5-3B-Instruct + reordenador, k = 3; sin GPU, las preguntas nuevas las contesta la v2, de 1,5B, y el cuaderno lo avisa).
