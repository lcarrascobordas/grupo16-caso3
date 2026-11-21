# Tareas para Claude Code

Una sesión nueva («+ Nuevo») por tarea, con el repositorio `grupo16-caso3` elegido en «Repo». Copia el texto de la tarea tal cual.

---

## Tarea 1 · Auditoría independiente con tres subagentes

```
Lee CLAUDE.md y docs/enunciado.md. Es una auditoría de solo lectura: no modifiques, no crees ni borres ningún fichero y no hagas commits.

Lanza tres subagentes en paralelo, cada uno con un encargo independiente:

1) Subagente «cifras»: comprueba, número por número, que cada cifra de evaluacion/resultados.md (porcentajes, fracciones, tokens, segundos, milisegundos, puestos rango_oro, identificadores docNN_vNNN, listas de preguntas arregladas y con regresión, y las sumas como «unos 11 s por consulta») está en rag/salidas/tablas.md o, solo para el coste con k = 5 y las similitudes del umbral, en las salidas de las celdas de rag/01_rag.ipynb (léelo como JSON). Haz una tabla: cifra, frase de resultados.md, dónde está, ¿coincide?

2) Subagente «coherencia»: comprueba que tablas.md es coherente consigo mismo y con rag/salidas/detalle_*.csv, fallos_*.csv y rag/revision_manual.csv: denominadores de la fidelidad (respondibles con el oro dentro de k = 3), correctas = respondibles correctas + abstenciones correctas, número de fallos por sitio, arregladas y regresiones de cada experimento, y la revisión a mano (16/25, 12/19, 4/5, discrepancias P03, P12 y P14).

3) Subagente «enunciado»: compara el contenido de rag/ y evaluacion/ con cada punto de los apartados 2, 3, 5 y 6 del enunciado (incluida la rúbrica y los bonus): 20 documentos con manifiesto completo, 25 preguntas (15 normales, 5 difíciles, 5 sin respuesta) con oro anotado, ≥ 150 fragmentos, las cuatro medidas, barrido en k con tabla completa, cada fallo en uno de los cuatro sitios justificado con lo que se recuperó, dos arreglos con antes/después y regresión, toda respuesta citada, regla de abstención que no es un umbral, bonus (tabla de dos encoders, reordenador y si mueve algo, acierto@1 de ventana y secciones), README.md de cinco líneas, semilla fijada, y que rag/ + evaluacion/ pesan menos de 20 MB. Lee también el código de rag/01_rag.ipynb y busca errores reales de lógica (medidas, regla de abstención, rango del oro, regresiones).

Al final, junta las conclusiones de los tres en una sola lista ordenada por gravedad, separando:
A) errores reales (cifras que no cuadran, requisitos que faltan, fallos de lógica), con la prueba de cada uno;
B) mejoras opcionales de redacción;
C) lo que está bien.
Si todo está bien, dilo claramente.
```

---

## Tarea 2 · Guía para practicar la defensa (no son las notas)

```
Lee CLAUDE.md, docs/enunciado.md (apartado 7), evaluacion/resultados.md, rag/salidas/tablas.md y rag/salidas/fallos_final.csv. Es una tarea de solo lectura: no modifiques ni crees ficheros; responde en el chat.

Prepara una guía de estudio para que el grupo practique la defensa sin IA. Las notas de la defensa las escribiremos nosotros a mano; tú solo nos ayudas a entender y practicar:

1) Para cada una de las tres preguntas del apartado 7, explica la respuesta con nuestras cifras y en palabras sencillas: (i) una pregunta que falla y en cuál de los cuatro sitios falla y por qué (propón dos ejemplos: P20, no recuperado, y P05 o P17, recuperado y mal respondido); (ii) por qué k = 3, qué ganamos y qué pagamos al subirlo, con nuestra tabla; (iii) qué hace el sistema cuando la respuesta no está en el corpus y por qué un umbral de similitud no bastaba, con nuestros números.
2) Diez preguntas de repaso que nos podría hacer el profesor (por ejemplo: qué es el fragmento de oro, qué diferencia hay entre acierto@3 y fidelidad, por qué P03 la da por buena la medida automática, qué hace el reordenador y cuánto cuesta, por qué descartamos v2, qué pasa si no hay GPU), cada una con su respuesta corta y la cifra que la respalda.
3) Los errores típicos que no debemos cometer al responder (por ejemplo, confundir el 95 % de acierto@3 con un 95 % de respuestas correctas).
```
