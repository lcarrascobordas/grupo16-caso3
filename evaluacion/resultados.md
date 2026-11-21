# Resultados · Nota en Claro, RAG sobre la PAU de Madrid (grupo 16)

Cifras de `rag/01_rag.ipynb` (semilla 42, decodificación voraz): tablas en `rag/salidas/tablas.md`; coste con k = 5, similitudes del umbral y comparación de la revisión a mano, en las salidas de sus celdas. Corpus: 20 documentos públicos, 256 fragmentos de 250 palabras con 35 de solape. 25 preguntas (15 normales, 5 difíciles, 5 sin respuesta); el oro es el fragmento que contiene el ancla literal. **Referencia:** e5-small + Qwen2.5-1.5B. **Final:** e5-small + reordenador + Qwen2.5-3B. Ambos con k = 3.

## 1. Medidas

| | Referencia | Final |
|------------|--------------|--------------|
| Acierto@1 / @3 / @5 / @10 | 60 / 80 / 85 / 90 % | 75 / 95 / 95 / 95 % |
| Fidelidad | 3/16 | 11/19 (a mano 12/19) |
| Abstención (5 sin respuesta) | 5/5 | 4/5 |
| Abstención indebida (20) | 16/20 | 7/20 |
| Correctas | 8/25 | 15/25 (a mano 16/25) |

**Coste** por consulta (referencia → final): prompt 1.650 → 1.914 tokens; generar 1,9 → 4,3 s (T4); reordenar 0 → 6.616 ms (CPU); buscar 52 → 43 ms. Una vez: indexar 256 fragmentos (89.569 tokens), 92 s. **Fidelidad**: de las respondibles con el oro entre los 3 fragmentos que lee el modelo, cuántas citan un oro y dan el dato clave. **Revisión a mano** (`rag/revision_manual.csv`; «sí» = correcta y respaldada por el fragmento citado): coincide con la automática en 22 de 25. P03 dice que «se penalizan» los dos primeros errores, al revés que el documento (la medida no ve la negación); P12 y P14 son correctas, pero con otras palabras.

## 2. Barrido en k

| k | 1 | 3 | 5 | 10 |
|----------------|---|---|---|---|
| Acierto@k | 60 % | 80 % | 85 % | 90 % |
| Tokens (≈) | 350 | 1.050 | 1.749 | 3.499 |

En la referencia, de 1 a 3 se ganan 4 preguntas por unos 700 tokens más. Con el reordenador, @3 = @10 = 95 %, así que k = 5 no trae ningún oro nuevo. Medido (final con k = 5 frente a k = 3): correctas 15 → 14 (regresión automática en P03, que a mano ya era incorrecta), fidelidad 11/19 → 10/19, prompt 1.914 → 2.890 tokens (+51 %), generar 4,3 → 5,2 s. Elegimos k = 3.

## 3. Diagnóstico

**Referencia, 17 fallos:** recuperado y mal respondido 13 (P01, P02, P03, P05, P06, P09, P10, P12, P13, P15, P16, P17, P19: el modelo dice NO CONSTA, cita mal o no da el dato); enterrado 2 (P08 en el puesto 7, P18 en el 5); no recuperado 2 (P14 en el 14, P20 en el 36); no indexado 0. **Final, 10 fallos** (detalle en `rag/salidas/fallos_final.csv`; P12 y P14 lo son solo para la medida automática):

| Preguntas | Sitio | Qué recuperó y qué pasó |
|----|-----|--------------|
| P05, P10, P16 | mal respondido | Oro en el top 3 con la norma explícita (doc02_v000 «pantalla gráfica», doc05_v000 DNI «en soporte físico», doc05_v001 «tener al alcance»); NO CONSTA. |
| P17, P19 | mal respondido | Oro en el top 3; la regla de cifras bloquea: el 0 de P17 está en doc05_v001 y cita doc11_v000; «2025» no está en doc16_v005 (P19 además omitía 2027). |
| P18 | mal respondido | Oro en los puestos 2 y 3 (doc08_v021, doc08_v020); el primero, doc13_v009, trata de la tercera corrección. NO CONSTA: no separa el error de suma (nunca baja la nota) de la segunda corrección (puede bajarla). |
| P20 | no recuperado | Pregunta doble (doc19_v011, «30 minutos»; doc19_v003, plazo): el oro no está completo hasta el puesto 36. |
| P25 | no se abstuvo | Cita doc15_v011 (becas) como si diera el precio del crédito. |

## 4. Dos arreglos medidos, con regresión

| Cada fila frente a la anterior | @1 | @3 | Fidelidad | Abst. (5) | Indebida (20) | Correctas |
|----------|--|--|---|--|---|---|
| Referencia | 60 % | 80 % | 3/16 | 5/5 | 16/20 | 8/25 |
| Arreglo 1: generador v3 | 60 % | 80 % | 8/16 | 4/5 | 7/20 | 12/25 |
| Arreglo 2: + reordenador | 75 % | 95 % | 11/19 | 4/5 | 7/20 | 15/25 |

**Arreglo 1** (sitio «mal respondido», 13 de 17 fallos). v2 (mismo 1,5B; ejemplos, pregunta repetida y cita buscada por el código) da 9/25, pero rompe P04, P11 y P23: descartada. v3 (3B, mismas instrucciones) arregla P02, P09, P12, P13 y P15. Regresión: P25 (deja de abstenerse). **Arreglo 2** (sitios «enterrado» y «no recuperado»). Cross-encoder `mmarco-mMiniLMv2-L12` sobre el top 20: sube al top 3 el oro de P08 (puesto 7), P14 (14) y P18 (5). Arregla P08, y también P01, P03 y P06, porque cambian los fragmentos que acompañan al oro. Regresión: P12 (correcta a mano); +6,6 s por consulta.

**Bonus** (cada variante frente a la referencia; nos quedamos con la ventana fija y el reordenador):

| Variante | @1 | @3 | @10 | Correctas | Nota |
|-------|--|--|--|---|-------|
| e5-small, ventana fija | 60 % | 80 % | 90 % | 8/25 | dim. 384; indexar 92 s |
| e5-base | 65 % | 85 % | 90 % | 10/25 | dim. 768; 272 s |
| paraphrase-MiniLM-L12 | 25 % | 45 % | 65 % | — | lee solo 128 tokens (de unos 350) |
| Troceado por secciones | 60 % | 75 % | 85 % | 7/25 | 396 fragmentos; rompe P04, P07 |
| Reordenador | 75 % | 95 % | 95 % | 9/25 | arregla P09, P15; rompe P11 |

## 5. Abstención y cita

Toda respuesta lleva cita literal, título, docNN, fecha del documento y página; el código comprueba que la cita existe, pero no que respalde toda la respuesta (P02, P03). El sistema se calla si (1) el modelo dice NO CONSTA, (2) la cita no está en los fragmentos recuperados (si es casi literal, se enseña el trozo exacto; v2/v3 antes buscan una frase con la mitad de las palabras clave: 0/14 veces) o (3) una cifra de la respuesta no está en el fragmento citado. **No es un umbral:** la similitud del primer fragmento va de 0,851 a 0,915 en las respondibles y de 0,849 a 0,889 en las sin respuesta, y P22 (0,889) supera a 11 respondibles. El mejor umbral elegido a posteriori (0,8676, justo la similitud de P14) rechazaría 4/5 sin respuesta y 1/20 respondibles (P18), pero está ajustado a estas respuestas y no comprueba las cifras (P19 lo frena la regla 3).

## 6. Límites y reproducibilidad

Todo se eligió sobre las mismas 25 preguntas: cifras optimistas. Tras ver la referencia, añadimos oro alternativo de doc08 y doc09 en P01, P04, P11, P17 y P18. Propuestos, no medidos: dos citas (P17, P19), dividir preguntas dobles (P20) y aplicar prohibiciones explícitas (P05, P10, P16). En `preguntar()` el modelo omite una condición («en caso de reiteración»). Nombres de personas: «[nombre omitido]» en el texto indexado (los PDF, como se publicaron). **Reproducibilidad:** 5/5 respuestas regeneradas sin caché idénticas (T4); desde el zip en otra cuenta, mismas tablas con GPU (y 5/5) y sin GPU (desde la caché); solo cambian los tiempos.
