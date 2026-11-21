# Nota en Claro · Caso III (RAG sobre la PAU de Madrid) · grupo 16

Este fichero lo lee Claude Code al empezar cada sesión. **El proyecto está terminado**: el sistema está en `rag/01_rag.ipynb`, ya ejecutado en Google Colab con GPU T4 (las salidas están guardadas dentro del cuaderno), los resultados en `rag/salidas/` y el informe en `evaluacion/resultados.md`. Tu trabajo aquí es **solo revisar y explicar**. El enunciado está en `docs/enunciado.md`.

## Estructura
```
rag/                      (va en el zip de entrega)
  01_rag.ipynb            todo el sistema, ya ejecutado (44 celdas, salidas guardadas)
  README.md               arranque en 5 líneas
  manifiesto.csv          los 20 documentos (título, organismo, URL, fechas, licencia)
  descargar_corpus.py     descarga los PDF a partir del manifiesto
  revision_manual.csv     revisión a mano de las 25 respuestas finales
  corpus/                 20 PDF
  texto/                  texto limpio y anonimizado de cada PDF (generado)
  salidas/                generado: tablas.md, versiones.txt, cache_generacion.json, detalle_*.csv, fallos_*.csv
evaluacion/               (va en el zip de entrega)
  preguntas.json          25 preguntas con anclas de oro
  resultados.md           informe de dos páginas
docs/                     enunciado e instrucciones (NO va en el zip)
CLAUDE.md                 este fichero (NO va en el zip)
```
El zip de entrega (`grupo16_caso_3.zip`) contiene exactamente `rag/` y `evaluacion/`.

## Reglas (obligatorias)
- **No modifiques, no crees y no borres ningún fichero.** No hagas commits ni ramas. Todo lo que tengas que decir va en tu respuesta en el chat.
- **No ejecutes el cuaderno ni descargues modelos** (aquí no hay GPU ni hace falta). Para leer las salidas del cuaderno, abre `rag/01_rag.ipynb` como JSON (campo `outputs` de cada celda) con Python.
- **Fuente de las cifras:** `rag/salidas/tablas.md` y, solo para el coste con k = 5 y las similitudes del umbral, las salidas impresas de las celdas del cuaderno. Si una cifra no está en ninguno de los dos sitios, dilo; nunca la inventes.
- **Decisiones ya tomadas que no hay que reabrir:** no se ajusta el sistema, el prompt, las preguntas ni la medida automática mirando los fallos de estas 25 preguntas (sería ajustar al examen); «fidelidad» es la definición del enunciado; se dan dos mediciones (automática 15/25 y revisión a mano 16/25) y sus discrepancias (P03, P12, P14) se explican como hallazgo; el cuaderno no se vuelve a ejecutar. Puedes señalar riesgos, pero distingue claramente los errores reales de las mejoras opcionales.
- Usa **subagentes** en paralelo cuando la tarea lo pida, con encargos independientes, y junta después sus conclusiones.
- Escribe en español, claro y concreto: el grupo tiene que poder defenderlo sin IA.

## Estado final (para comprobar, no para copiar a ciegas)
- Referencia (e5-small + ventana fija + Qwen2.5-1.5B v1, k = 3): acierto@1/3/5/10 = 60/80/85/90 %, fidelidad 3/16, abstención 5/5, abstención indebida 16/20, 8/25 correctas.
- Final (e5-small + reordenador + Qwen2.5-3B v3, k = 3): 75/95/95/95 %, fidelidad 11/19, abstención 4/5, indebida 7/20, 15/25 correctas; a mano 16/25, fidelidad 12/19, abstención 4/5.
- Reproducibilidad: 5/5 respuestas regeneradas sin caché iguales en una T4. Probado además desde el zip en otra cuenta de Google: con GPU, mismas tablas y 5/5; sin GPU, mismas tablas desde la caché (solo cambian los tiempos).

## Cómo funciona el sistema (decisiones ya tomadas)

### 1. Extracción y limpieza (pypdf, página a página)
- `reparar_texto`: ligaduras mal codificadas (`Ɵ`→`ti`, `İ`→`fí`, viñetas `\uf0b7` `\uf0a7` `\uf076` `\uf0d8` `●`→`•`), `unicodedata.normalize('NFKC')`, y unir letras capitulares separadas (una línea que solo tiene una mayúscula, con viñeta o `¿` opcional, seguida de una línea que empieza por letra: «P\nRUEBA» → «PRUEBA»).
- `quitar_indice`: si el documento tiene una línea exacta `TEXTO CONSOLIDADO` (BOE), se quita todo lo que va de la línea `ÍNDICE` a `TEXTO CONSOLIDADO`.
- Cabeceras y pies: solo en documentos de ≥ 4 páginas. Se cuentan las 3 primeras y 3 últimas líneas de cada página que sean «de texto» (≥ 60 % letras). Una línea repetida en ≥ max(3, 50 % de las páginas) es cabecera, salvo si es un artículo/capítulo/disposición o empieza por `¿`. Se conserva la primera vez que aparece (el título) y se quita en las demás. Los números se ignoran al comparar solo en líneas de paginación (las que contienen «pág»).
- Se quitan también: números de página sueltos (`12`, `Página 3 de 8`), líneas de índice con puntos (`(\.\s?){2,}\s*\d+\s*$`), pies `- 1 -`, `2026   5` y `P á g i n a 1 | 12`. Se unen las palabras partidas con guion a final de línea.
- Se guarda el texto limpio en `rag/texto/docNN.txt` y una tabla por documento (páginas, caracteres, caracteres/página, % quitado). Avisar de los documentos con < 800 caracteres/página.

### 2. Anonimización (antes de trocear)
Sustituir por `[nombre omitido]`, tolerando saltos de línea y mayúsculas: doc07 `FELIPE R.` y `Félix Bolaños García`; doc17 `Rosa María de la Fuente Fernández`; doc18 `Isabel Carrillo Ramiro`. Comprobar que no queda ninguno.

### 3. Troceado
- Referencia: ventana fija de 250 palabras con 35 de solape (≈ 350-400 tokens), guardando la página de inicio. Ids `docNN_v000`.
- Bonus: por secciones (artículos, capítulos, disposiciones, títulos en mayúsculas, apartados numerados cortos y preguntas `¿…?`); secciones < 40 palabras se juntan con la siguiente; las > 250 se parten en ventanas que llevan delante el título de la sección. Ids `docNN_s000`.
- Mínimo exigido: 150 fragmentos (salen ≈ 256 con ventana y ≈ 396 con secciones).

### 4. Fragmento de oro (a partir de `preguntas.json`)
- `normaliza(s)`: NFKC, minúsculas, todo lo que no sea letra/dígito/%/€ → espacio, espacios colapsados.
- Cada ancla es `{"doc", "texto"}` o `{"alternativas": [...]}`. El oro de un ancla es el conjunto de fragmentos de ese documento que contienen el ancla entera (normalizada). Una pregunta con varias anclas solo acierta en k si todas están cubiertas: `rango_oro = max` sobre anclas del `min` puesto de sus fragmentos.
- Validar al cargar: tipos `normal|dificil|sin_respuesta`, anclas de ≥ 5 palabras que existan literalmente en su documento. Si un ancla no existe, parar con un error claro.
- `dato_clave`: lista de datos que deben aparecer **todos** en la respuesta; cada uno admite variantes separadas por `|`.

### 5. Recuperación
- Encoder de referencia `intfloat/multilingual-e5-small` (prefijos `query: ` / `passage: `), embeddings normalizados, coseno con numpy, orden estable. Alternativa `intfloat/multilingual-e5-base`; comparación de clase `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (corta a 128 tokens: contarlo).
- Reordenador `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` sobre los 20 primeros candidatos (en CPU).
- `K_GEN = 3` fragmentos al generador.

### 6. Generación, cita y abstención
- Versiones: **v1** (referencia) `Qwen/Qwen2.5-1.5B-Instruct` con instrucciones estrictas; **v2** el mismo modelo con instrucciones con dos ejemplos inventados (biblioteca) y aviso de que el estudiante usa otras palabras, pregunta repetida al principio, y cita localizada por el código si la del modelo no es literal; **v3** como v2 con `Qwen/Qwen2.5-3B-Instruct` (con GPU genera; sin GPU sus respuestas se leen de `rag/salidas/cache_generacion.json` y `preguntar()` usa la v2 para preguntas nuevas).
- Formato obligatorio de salida: `RESPUESTA:` / `FRAGMENTO:` / `CITA:`, o `RESPUESTA: NO CONSTA`. Los fragmentos llegan como `[docNN_v012] Título (fecha)\ntexto`.
- **Regla de abstención (no es un umbral de similitud)**: el sistema se calla si (1) el modelo dice NO CONSTA, (2) la cita no está en ningún fragmento recuperado (literal tras normalizar, o ≥ 80 % de sus trigramas; si es casi literal, al usuario se le enseña el trozo exacto del documento) y, en v2/v3, tampoco hay un trozo de ≤ 40 palabras con ≥ 50 % de las palabras clave de la respuesta (y ≥ 2), o (3) alguna cifra de la respuesta que no está en la pregunta no aparece en el fragmento citado (las cifras escritas con letras cuentan: «tres» = 3).
- Respuesta final: texto + «Fuente: «cita» — título [docNN, fecha_documento, pág. N, id]». Abstención: «No consta en los documentos del corpus de Nota en Claro, así que no puedo contestarlo.»

### 7. Medidas (todas sobre las mismas 25 preguntas)
- Acierto@k, k ∈ {1, 3, 5, 10}, sobre las 20 respondibles.
- Fidelidad (definición del enunciado): de las respondibles con todo el oro dentro de los `k_gen` fragmentos, cuántas no se abstienen, citan un fragmento de oro y dan el `dato_clave` **en la respuesta** (no basta con la cita).
- Abstención en las 5 sin respuesta; abstención indebida en las 20 respondibles; correctas de 25.
- Coste: una vez (fragmentos, tokens del corpus, segundos de indexar) y por consulta (ms de buscar, ms de reordenar, tokens de prompt y de salida, segundos de generar).
- Demostración de que un umbral no basta: rango de similitud del primer fragmento en respondibles y sin respuesta, y el mejor umbral a posteriori.

### 8. Diagnóstico
Cada fallo en uno de los cuatro sitios: no indexado (ningún fragmento contiene el ancla), no recuperado (oro fuera del top-10), recuperado pero enterrado (top-10 pero por debajo de `k_gen`), recuperado y mal respondido (incluye las sin respuesta que no se abstienen). Guardar `fallos_*.csv` con top-3, fragmento citado, motivo, respuesta y salida del modelo.

### 9. Experimentos (cada uno con antes/después y lista de regresiones)
Referencia (e5-small + ventana + v1); generador v2; generador v3; reordenador; encoder e5-base; troceado por secciones; **encadenado**: mejor generador + reordenador frente a ese generador; y el sistema final con k_gen = 5 frente a k_gen = 3. Bonus: tabla de los tres encoders (solo recuperación), reordenador sí/no, ventana frente a secciones.

### 10. Salidas
`tablas.md` con todo lo anterior, `versiones.txt` (librerías, modelos, GPU), y `revision_manual.csv` con las 25 respuestas del sistema final, ya revisadas a mano por el grupo (`correcto_manual` y `justificacion`); el cuaderno comprueba que siguen coincidiendo con las respuestas actuales y calcula fidelidad, abstención y correctas revisadas a mano.

