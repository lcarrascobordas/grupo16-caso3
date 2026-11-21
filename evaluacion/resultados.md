# Resultados · Nota en Claro, RAG sobre la PAU de Madrid (grupo 16)

Todas las cifras salen de `rag/01_rag.ipynb` (semilla 42, decodificación voraz): de `rag/salidas/tablas.md`, salvo el coste con k = 5 y las similitudes del umbral, que salen impresos en sus celdas. Corpus: 20 documentos públicos, 256 fragmentos de ventana fija (250 palabras, 35 de solape). Evaluación: 25 preguntas (15 normales, 5 difíciles, 5 sin respuesta); el oro de cada una es el fragmento que contiene su ancla literal (ninguna ancla queda partida por el troceado). **Referencia:** e5-small + Qwen2.5-1.5B, k = 3. **Final:** e5-small + reordenador + Qwen2.5-3B (v3), k = 3.

## 1. Las cuatro medidas

| Medida | Referencia | Final |
|----------|------|------|
| Acierto@1 / @3 / @5 / @10 | 60 / 80 / 85 / 90 % | 75 / 95 / 95 / 95 % (19/20 desde k = 3) |
| Fidelidad (respondibles con el oro entre los 3 que lee el modelo) | 19 % (3/16) | 58 % (11/19) |
| Abstención en las 5 sin respuesta | 100 % (5/5) | 80 % (4/5) |
| Abstención indebida en las 20 respondibles | 80 % (16/20) | 35 % (7/20) |
| Correctas (de 25) | 8/25 | 15/25 |

Fidelidad = de las respuestas con el oro entre los 3 fragmentos que lee el modelo, cuántas citan un fragmento de oro y dan el dato clave. **Revisión a mano** de las 25 respuestas finales (`rag/revision_manual.csv`; «sí» = correcta y todo lo que afirma está en el fragmento citado): 16/25 correctas, fidelidad 12/19, abstención 4/5. Coincide con la automática en 22 de 25: P03 la da por buena la automática, pero dice que «se penalizan» los dos primeros errores, lo contrario del documento (la medida solo busca «dos primeros»); P12 y P14 son correctas, pero escriben el dato con otras palabras («entre el 18 y el 24», «orientándolos»).

**Coste.** Una vez: 256 fragmentos, 89.569 tokens, 92 s para indexar en CPU. Por consulta (referencia → final): buscar 52 → 43 ms (misma búsqueda: es ruido de medida); reordenar 0 → 6.616 ms (en CPU, sobre el top 20); prompt 1.650 → 1.914 tokens; salida 43 → 78 tokens; generar 1,9 → 4,3 s (GPU T4). El final cuesta unos 11 s por consulta, frente a unos 2 s de la referencia.

## 2. Barrido en k y elección de k = 3

| k | 1 | 3 | 5 | 10 |
|----------|---|---|---|---|
| Acierto@k (referencia) | 60 % | 80 % | 85 % | 90 % |
| Tokens de contexto por consulta (≈) | 350 | 1.050 | 1.749 | 3.499 |

De 1 a 3 se ganan 4 preguntas por unos 700 tokens más. Con el reordenador, @3 = @5 = @10 = 95 %: subir a k = 5 no trae ningún oro nuevo. Medido (`final_k5`, antes = final con k = 3): correctas 15 → 14 (ninguna arreglada; la regresión, según la medida automática, es P03, que a mano ya era incorrecta con k = 3), fidelidad 58 → 53 % (10/19), prompt 1.914 → 2.890 tokens, generación 4,3 → 5,2 s. Cuesta un 51 % más de prompt y no gana nada: nos quedamos con k = 3.

## 3. Diagnóstico: cada fallo en su sitio

Referencia (17 fallos): recuperado y mal respondido 13, recuperado pero enterrado 2 (P08 en el puesto 7, P18 en el 5), no recuperado 2 (P14 en el 14, P20 en el 36), no indexado 0. Final (10 fallos según la medida automática):

| Pregunta | Sitio | Qué recuperó y qué hizo el sistema |
|---|----|----------------|
| P05 | mal respondido | Oro en el puesto 1 (doc02_v000: la calculadora no puede tener «pantalla gráfica»). El modelo dice NO CONSTA: no aplica la prohibición a «una calculadora que haga gráficas». |
| P10 | mal respondido | Oro en el puesto 1 (doc05_v000: solo vale el DNI «en soporte físico»). Dice NO CONSTA. |
| P16 (difícil) | mal respondido | Oro en el puesto 3 (doc05_v001: se sanciona «el simple hecho de tener al alcance» el dispositivo). Dice NO CONSTA ante «apagado en el bolsillo». |
| P17 (difícil) | mal respondido | Los dos datos están en el top 3. El modelo da los dos datos (mochila y un 0), pero cita doc11_v000 y el 0 está en doc05_v001: la regla de cifras lo bloquea. Con una sola cita no puede respaldar las dos partes. |
| P18 (difícil) | mal respondido | Oro en el top 3 (doc13_v009, doc08_v020/v021). Dice NO CONSTA: no separa el error de suma (nunca baja la nota) de la segunda corrección (puede bajarla). |
| P19 (difícil) | mal respondido | Oro en el top 3. La regla bloquea «2025», que no está en el fragmento citado (doc16_v005). Además omitía las notas de 2027 y no decía que las de 2024 ya no valen para 2027-2028. |
| P20 (difícil) | no recuperado | Pregunta doble (tiempo extra y plazo). El fragmento de doc19 con «máximo 30 minutos» queda en el puesto 36; arriba salen doc13_v007, doc17_v012 y doc15_v008. |
| P25 (sin resp.) | no se abstuvo | Cita doc15_v011 (becas: «cubre precio oficial de los créditos») como si diera el precio, que no está en el corpus. |
| P12, P14 | mal respondido (automática) | Oro en el puesto 1; a mano son correctas (§1). |

## 4. Dos arreglos medidos, con regresión

| Sistema (cada fila se compara con la anterior) | @1 | @3 | Fidelidad | Abstención (5) | Indebida (20) | Correctas |
|--------|--|--|----|---|---|--|
| Referencia | 60 % | 80 % | 19 % (3/16) | 100 % (5/5) | 80 % (16/20) | 8/25 |
| Arreglo 1: generador v3 | 60 % | 80 % | 50 % (8/16) | 80 % (4/5) | 35 % (7/20) | 12/25 |
| Arreglo 2: v3 + reordenador | 75 % | 95 % | 58 % (11/19) | 80 % (4/5) | 35 % (7/20) | 15/25 |

**Arreglo 1: el generador (sitio «recuperado y mal respondido», 13 de 17 fallos).** Primero, solo instrucciones (v2: el mismo 1,5B con ejemplos, la pregunta al principio y la cita buscada por el código): correctas 8 → 9, pero rompe P04, P11 y P23, y se descarta. Después, v3: el modelo de 3B con esas instrucciones. Arregla P02, P09, P12, P13 y P15. Regresión: P25 (deja de abstenerse).

**Arreglo 2: el reordenador (sitios «enterrado» y «no recuperado» dentro del top 20; P20, en el puesto 36, queda fuera).** Cross-encoder `mmarco-mMiniLMv2-L12` sobre los 20 primeros, encadenado sobre v3. Arregla P01, P03, P06 y P08. Regresión: P12 (correcta en la revisión a mano). Precio: +6,6 s por consulta en CPU.

**Bonus** (cada variante frente a la referencia: e5-small, ventana fija, Qwen 1,5B):

| Variante | @1 | @3 | @10 | Correctas | Notas |
|------|--|--|--|---|-----------|
| e5-small, ventana (referencia) | 60 % | 80 % | 90 % | 8/25 | dim. 384, indexar 92 s |
| e5-base | 65 % | 85 % | 90 % | 10/25 | dim. 768, 272 s; sin regresión |
| paraphrase-MiniLM-L12 | 25 % | 45 % | 65 % | — | 18 s; solo lee 128 tokens (fragmentos de ~350): probablemente parte de la caída |
| Troceado por secciones | 60 % | 75 % | 85 % | 7/25 | rompe P04 y P07: nos quedamos con la ventana fija |
| Reordenador (top 20) | 75 % | 95 % | 95 % | 9/25 | sí mueve: arregla P09 y P15, rompe P11 |

Preferimos el reordenador (@3 95 %) a e5-base (85 %).

## 5. Abstención y cita

Cuando contesta, la respuesta sale con la frase literal, el título, el docNN, la fecha del documento y la página. El sistema se calla (no hay umbral de similitud) si: (1) el modelo dice NO CONSTA; (2) la cita no está en ningún fragmento recuperado (si está casi literal, se enseña el trozo exacto del documento); o (3) alguna cifra de la respuesta no está escrita en el fragmento citado. **Por qué no basta un umbral:** la similitud del primer fragmento va de 0,851 a 0,915 en las respondibles y de 0,849 a 0,889 en las sin respuesta. P22 (0,889) puntúa más que 11 respondibles. El mejor umbral elegido a posteriori sobre estas mismas preguntas (0,8676) rechazaría 4/5 sin respuesta y 1/20 respondibles, pero queda a 0,0003 de P13 y está ajustado mirando las respuestas. Además, un umbral no comprueba si las cifras de la respuesta están en la cita: eso lo hace la regla 3 (P19).

## 6. Límites

Generador, reordenador y k se eligieron sobre las mismas 25 preguntas: las cifras son optimistas. Añadimos como oro alternativo doc08 (P01, P11, P18) y doc09 (P04, P17), que también contienen la respuesta; todas las cifras usan el oro corregido. Arreglos propuestos y no medidos: dos citas por respuesta (P17, P19), dividir las preguntas dobles en dos búsquedas (P20) y que el modelo aplique las prohibiciones explícitas (P05, P10, P16). doc15 (una presentación) tiene poco texto por página y doc20 es una tabla que puede perder estructura. En el texto indexado, los nombres de personas se sustituyen por «[nombre omitido]»; los PDF se entregan tal como se publicaron, con las firmas de sus cargos públicos. En el ejemplo de `preguntar()`, el modelo omite una condición de la cita («en caso de reiteración»). **Reproducibilidad:** 5/5 respuestas regeneradas sin caché coinciden letra por letra (P01, P04, P09, P21, P24) en una T4 (versiones en `rag/salidas/versiones.txt`). Probado desde el zip en otra cuenta: con GPU, mismas tablas y 5/5; sin GPU, mismas tablas desde la caché (solo cambian los tiempos y, en la salida del umbral, una similitud en la sexta cifra decimal).
