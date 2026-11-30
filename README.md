# Nota en Claro - Asistente RAG sobre la PAU de Madrid (grupo 16, Caso III)

Asistente que responde preguntas de estudiantes sobre la PAU de Madrid a partir de 20 documentos públicos (BOE, BOCM, Comunidad de Madrid y universidades madrileñas). Cuando responde, lo hace siempre con una cita literal (documento, fecha y página), y se abstiene cuando la respuesta no está en el corpus.

Asignatura: Deep Learning para Business Analytics (Universidad Pontificia Comillas, ICADE).

## Contenido del repositorio

| Carpeta o fichero | Qué es |
|---|---|
| `rag/01_rag.ipynb` | Todo el sistema y la evaluación, ya ejecutado en Google Colab (GPU T4), con las salidas guardadas |
| `rag/README.md` | Cómo ejecutarlo, en cinco líneas |
| `rag/manifiesto.csv` | Los 20 documentos: título, organismo, URL, fechas y licencia |
| `rag/corpus/` | Los 20 PDF (`rag/descargar_corpus.py` los vuelve a descargar) |
| `rag/texto/` | El texto limpio de cada documento (los nombres de personas se sustituyen por «[nombre omitido]») |
| `rag/salidas/` | Generado por el cuaderno: `tablas.md` (todas las tablas), `cache_generacion.json` (respuestas del modelo), `versiones.txt` y los CSV de detalle y de fallos |
| `rag/revision_manual.csv` | Nuestra revisión a mano de las 25 respuestas del sistema final |
| `evaluacion/preguntas.json` | 25 preguntas propias (15 normales, 5 difíciles y 5 sin respuesta en el corpus), con el fragmento de referencia anotado |
| `evaluacion/resultados.md` | Informe de resultados (dos páginas) |
| `CLAUDE.md`, `docs/tareas_claude_code.md` | Instrucciones y tareas de la auditoría con Claude Code (ver abajo) |

Las carpetas `rag/` y `evaluacion/` son exactamente las del zip entregado (`grupo16_caso_3.zip`).

## Cómo funciona

- **Troceado:** ventanas de 250 palabras con 35 de solape (256 fragmentos).
- **Recuperación:** `multilingual-e5-small` y un reordenador cross-encoder (`mmarco-mMiniLMv2`) sobre los 20 primeros; k = 3.
- **Generación:** `Qwen2.5-3B-Instruct` con decodificación voraz y semilla 42.
- **Abstención** (no es un umbral de similitud): el sistema se calla si el modelo no encuentra la respuesta, si la cita no está en los fragmentos recuperados o si alguna cifra de la respuesta no está en el fragmento citado.

## Resultados principales

| | Referencia (Qwen2.5-1.5B) | Final (Qwen2.5-3B + reordenador) |
|---|---|---|
| Acierto@1 / @3 / @5 / @10 | 60 / 80 / 85 / 90 % | 75 / 95 / 95 / 95 % |
| Fidelidad | 3/16 | 11/19 (a mano, 12/19) |
| Abstención en las 5 sin respuesta | 5/5 | 4/5 |
| Respuestas correctas | 8/25 | 15/25 (a mano, 16/25) |

El informe (`evaluacion/resultados.md`) incluye además el barrido en k, el diagnóstico de cada fallo, los dos arreglos medidos con su comprobación de regresión y los bonus (comparación de encoders, reordenador y troceado por secciones).

**Reproducibilidad.** Al regenerar sin caché, 5 de 5 respuestas salen idénticas. Además, una compañera ejecutó el zip desde otra cuenta de Google, con GPU y sin GPU, y obtuvo las mismas tablas.

## Auditoría con Claude Code

Una vez terminado el sistema, usamos Claude Code como auditor independiente sobre este repositorio:

- **Reglas** (`CLAUDE.md`): solo lectura, sin modificar ficheros ni volver a ejecutar el cuaderno, y con las tablas generadas por el código como única fuente de cifras.
- **Tarea** (`docs/tareas_claude_code.md`): tres subagentes en paralelo. Uno comprobó cada cifra del informe contra las tablas y las salidas del cuaderno; otro revisó la coherencia de las tablas con los ficheros de resultados y con la revisión manual; el tercero comprobó cada requisito del enunciado y la lógica del código.
- **Resultado:** no encontró ninguna cifra incorrecta, y al recalcular las correctas de seis experimentos obtuvo las mismas. Nos señaló que el informe superaba las dos páginas (lo acortamos) y algunas precisiones de redacción (las aplicamos). También detectó dos casos límite en el código que no alteran ninguna métrica; los dejamos identificados como mejora futura, sin tocar el código, para que el cuaderno siga coincidiendo con su ejecución.

## Cómo ejecutarlo

1. Descargar el repositorio y subirlo a «Mi unidad» de Google Drive dentro de una carpeta llamada `grupo16_caso_3`. Basta con las carpetas `rag/` y `evaluacion/`.
2. Abrir `rag/01_rag.ipynb` en Google Colab con GPU T4 y pulsar **Entorno de ejecución → Ejecutar todas**. Sin GPU, el cuaderno reproduce las mismas cifras leyendo las respuestas guardadas en la caché.
3. Para hacer una pregunta nueva, usar `preguntar('¿…?')` en la última celda.

El enunciado del caso, que Claude Code leyó durante la auditoría (docs/enunciado.md), se ha retirado del repositorio público porque es material de la asignatura.
