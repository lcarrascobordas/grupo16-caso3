# Tablas generadas por 01_rag.ipynb (semilla 42, k_gen 3)

## Sistema de referencia

|                                                          | base        |
|:---------------------------------------------------------|:------------|
| acierto@1                                                | 60% (12/20) |
| acierto@3                                                | 80% (16/20) |
| acierto@5                                                | 85% (17/20) |
| acierto@10                                               | 90% (18/20) |
| fidelidad                                                | 19% (3/16)  |
| abstención (sin respuesta)                               | 100% (5/5)  |
| abstención indebida                                      | 80% (16/20) |
| correctas (total)                                        | 8/25        |
| contestadas con cita localizada por el código            | 0/4         |
| contestadas con cita casi literal (se muestra la exacta) | 0/4         |

## Barrido en k

|   k | acierto@k   |   tokens de contexto por consulta (≈) |
|----:|:------------|--------------------------------------:|
|   1 | 60%         |                                   350 |
|   3 | 80%         |                                  1050 |
|   5 | 85%         |                                  1749 |
|  10 | 90%         |                                  3499 |

## Coste

|                                                                |   referencia (v1) |   final (v3 + reordenador) |
|:---------------------------------------------------------------|------------------:|---------------------------:|
| fragmentos                                                     |             256   |                      256   |
| tokens del corpus (encoder)                                    |           89569   |                    89569   |
| fragmentos truncados por el encoder                            |               0   |                        0   |
| indexar: segundos (una vez)                                    |              91.5 |                       91.5 |
| por consulta: ms buscar                                        |              52.4 |                       42.9 |
| por consulta: ms reordenar                                     |               0   |                     6616.3 |
| por consulta: tokens de prompt (media)                         |            1650   |                     1914   |
| por consulta: tokens de salida (media)                         |              43   |                       78   |
| por consulta: segundos generar (media, generación real en GPU) |               1.9 |                        4.3 |

## Fallos del sistema de referencia

| id   | tipo    | pregunta                                                                                                                                                           | sitio                       |   rango_oro | top3                                 | chunk_citado   | motivo                              |
|:-----|:--------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------------------------|------------:|:-------------------------------------|:---------------|:------------------------------------|
| P01  | normal  | Si no estoy de acuerdo con mi nota, ¿cuánto tiempo tengo para pedir que me revisen el examen?                                                                      | recuperado y mal respondido |           1 | doc08_v020 | doc08_v021 | doc08_v004 |                | el modelo dice NO CONSTA            |
| P02  | normal  | ¿Cuánto cuesta matricularse en la PAU en Madrid si solo hago la parte obligatoria, sin asignaturas de la fase de admisión?                                         | recuperado y mal respondido |           1 | doc17_v006 | doc16_v001 | doc08_v006 |                | el modelo dice NO CONSTA            |
| P03  | normal  | En el examen de Matemáticas II, ¿cuántas faltas de ortografía me perdonan sin quitarme nota?                                                                       | recuperado y mal respondido |           1 | doc01_v001 | doc01_v000 | doc08_v016 |                | el modelo dice NO CONSTA            |
| P05  | normal  | ¿Puedo llevar al examen de Matemáticas una calculadora que haga gráficas?                                                                                          | recuperado y mal respondido |           1 | doc02_v000 | doc08_v012 | doc09_v006 |                | el modelo dice NO CONSTA            |
| P06  | normal  | En la preinscripción de la universidad, ¿cuántas carreras puedo pedir como máximo?                                                                                 | recuperado y mal respondido |           2 | doc16_v015 | doc16_v001 | doc16_v000 |                | el modelo dice NO CONSTA            |
| P08  | normal  | ¿Cuántos exámenes como máximo puede corregir cada profesor del tribunal?                                                                                           | recuperado pero enterrado   |           7 | doc18_v002 | doc18_v007 | doc08_v016 |                | el modelo dice NO CONSTA            |
| P09  | normal  | ¿Hasta qué fecha se podían pedir las adaptaciones para hacer la PAU 2026 en Madrid?                                                                                | recuperado y mal respondido |           1 | doc19_v003 | doc17_v001 | doc17_v012 | doc19_v003     |                                     |
| P10  | normal  | ¿Me vale el DNI del móvil para identificarme en el examen?                                                                                                         | recuperado y mal respondido |           1 | doc05_v000 | doc05_v001 | doc08_v018 |                | el modelo dice NO CONSTA            |
| P12  | normal  | Soy deportista de alto nivel y no puedo ir a la ordinaria por una competición. ¿Tengo que volver a matricularme para la extraordinaria y cuándo?                   | recuperado y mal respondido |           1 | doc12_v002 | doc12_v003 | doc16_v018 |                | el modelo dice NO CONSTA            |
| P13  | normal  | ¿Qué sanción hay si cometo una falta muy grave durante la PAU?                                                                                                     | recuperado y mal respondido |           1 | doc05_v001 | doc11_v001 | doc13_v007 |                | cita ausente o no literal           |
| P14  | normal  | ¿Para qué sirve el profesor de apoyo que manda mi instituto a la PAU?                                                                                              | no recuperado               |          14 | doc13_v000 | doc13_v007 | doc13_v009 |                | cita ausente o no literal           |
| P15  | normal  | Si me ingresan en el hospital y no puedo ir a la convocatoria ordinaria, ¿cómo me examino?                                                                         | recuperado y mal respondido |           1 | doc03_v001 | doc03_v000 | doc06_v019 |                | cita ausente o no literal           |
| P16  | dificil | Si llevo el móvil apagado en el bolsillo y no lo toco en todo el examen, ¿me pueden sancionar igualmente?                                                          | recuperado y mal respondido |           1 | doc05_v001 | doc11_v000 | doc11_v001 |                | el modelo dice NO CONSTA            |
| P17  | dificil | ¿Dónde tengo que guardar el móvil durante un examen de la PAU y qué me pasa si me encuentran un dispositivo no autorizado?                                         | recuperado y mal respondido |           2 | doc05_v001 | doc11_v000 | doc08_v013 | doc08_v013     | cifra no respaldada: ['18', '2026'] |
| P18  | dificil | Si pido revisión porque creo que me han sumado mal un punto, ¿me lo pueden corregir y luego acabar poniéndome menos nota que la que tenía?                         | recuperado pero enterrado   |           5 | doc13_v009 | doc07_v031 | doc08_v020 |                | el modelo dice NO CONSTA            |
| P19  | dificil | Aprobé asignaturas de la parte voluntaria en 2024. ¿Me sirven para pedir plaza en el curso 2026-2027? ¿Y en el 2027-2028?                                          | recuperado y mal respondido |           2 | doc20_v003 | doc20_v002 | doc20_v004 |                | cita ausente o no literal           |
| P20  | dificil | Tengo dislexia y tuve adaptaciones en Bachillerato. ¿Cuánto tiempo extra como máximo me pueden dar en cada examen de la PAU 2026 y hasta cuándo había que pedirlo? | no recuperado               |          36 | doc09_v000 | doc08_v006 | doc13_v007 |                | el modelo dice NO CONSTA            |

## Arreglo: generador_v2 (antes = base)

|                                                          | antes (base)   | después (generador_v2)   |
|:---------------------------------------------------------|:---------------|:-------------------------|
| acierto@1                                                | 60% (12/20)    | 60% (12/20)              |
| acierto@3                                                | 80% (16/20)    | 80% (16/20)              |
| acierto@5                                                | 85% (17/20)    | 85% (17/20)              |
| acierto@10                                               | 90% (18/20)    | 90% (18/20)              |
| fidelidad                                                | 19% (3/16)     | 31% (5/16)               |
| abstención (sin respuesta)                               | 100% (5/5)     | 80% (4/5)                |
| abstención indebida                                      | 80% (16/20)    | 65% (13/20)              |
| correctas (total)                                        | 8/25           | 9/25                     |
| contestadas con cita localizada por el código            | 0/4            | 0/8                      |
| contestadas con cita casi literal (se muestra la exacta) | 0/4            | 0/8                      |

Arregladas: ['P06', 'P09', 'P12', 'P17'] · Regresión: ['P04', 'P11', 'P23']

## Arreglo: generador_v3 (antes = base)

|                                                          | antes (base)   | después (generador_v3)   |
|:---------------------------------------------------------|:---------------|:-------------------------|
| acierto@1                                                | 60% (12/20)    | 60% (12/20)              |
| acierto@3                                                | 80% (16/20)    | 80% (16/20)              |
| acierto@5                                                | 85% (17/20)    | 85% (17/20)              |
| acierto@10                                               | 90% (18/20)    | 90% (18/20)              |
| fidelidad                                                | 19% (3/16)     | 50% (8/16)               |
| abstención (sin respuesta)                               | 100% (5/5)     | 80% (4/5)                |
| abstención indebida                                      | 80% (16/20)    | 35% (7/20)               |
| correctas (total)                                        | 8/25           | 12/25                    |
| contestadas con cita localizada por el código            | 0/4            | 0/14                     |
| contestadas con cita casi literal (se muestra la exacta) | 0/4            | 3/14                     |

Arregladas: ['P02', 'P09', 'P12', 'P13', 'P15'] · Regresión: ['P25']

## Arreglo: reordenador (antes = base)

|                                                          | antes (base)   | después (reordenador)   |
|:---------------------------------------------------------|:---------------|:------------------------|
| acierto@1                                                | 60% (12/20)    | 75% (15/20)             |
| acierto@3                                                | 80% (16/20)    | 95% (19/20)             |
| acierto@5                                                | 85% (17/20)    | 95% (19/20)             |
| acierto@10                                               | 90% (18/20)    | 95% (19/20)             |
| fidelidad                                                | 19% (3/16)     | 21% (4/19)              |
| abstención (sin respuesta)                               | 100% (5/5)     | 100% (5/5)              |
| abstención indebida                                      | 80% (16/20)    | 70% (14/20)             |
| correctas (total)                                        | 8/25           | 9/25                    |
| contestadas con cita localizada por el código            | 0/4            | 0/6                     |
| contestadas con cita casi literal (se muestra la exacta) | 0/4            | 1/6                     |

Arregladas: ['P09', 'P15'] · Regresión: ['P11']

## Arreglo: encoder_e5_base (antes = base)

|                                                          | antes (base)   | después (encoder_e5_base)   |
|:---------------------------------------------------------|:---------------|:----------------------------|
| acierto@1                                                | 60% (12/20)    | 65% (13/20)                 |
| acierto@3                                                | 80% (16/20)    | 85% (17/20)                 |
| acierto@5                                                | 85% (17/20)    | 85% (17/20)                 |
| acierto@10                                               | 90% (18/20)    | 90% (18/20)                 |
| fidelidad                                                | 19% (3/16)     | 29% (5/17)                  |
| abstención (sin respuesta)                               | 100% (5/5)     | 100% (5/5)                  |
| abstención indebida                                      | 80% (16/20)    | 75% (15/20)                 |
| correctas (total)                                        | 8/25           | 10/25                       |
| contestadas con cita localizada por el código            | 0/4            | 0/5                         |
| contestadas con cita casi literal (se muestra la exacta) | 0/4            | 0/5                         |

Arregladas: ['P01', 'P09'] · Regresión: ninguna

## Arreglo: secciones (antes = base)

|                                                          | antes (base)   | después (secciones)   |
|:---------------------------------------------------------|:---------------|:----------------------|
| acierto@1                                                | 60% (12/20)    | 60% (12/20)           |
| acierto@3                                                | 80% (16/20)    | 75% (15/20)           |
| acierto@5                                                | 85% (17/20)    | 85% (17/20)           |
| acierto@10                                               | 90% (18/20)    | 85% (17/20)           |
| fidelidad                                                | 19% (3/16)     | 13% (2/15)            |
| abstención (sin respuesta)                               | 100% (5/5)     | 100% (5/5)            |
| abstención indebida                                      | 80% (16/20)    | 85% (17/20)           |
| correctas (total)                                        | 8/25           | 7/25                  |
| contestadas con cita localizada por el código            | 0/4            | 0/3                   |
| contestadas con cita casi literal (se muestra la exacta) | 0/4            | 0/3                   |

Arregladas: ['P13'] · Regresión: ['P04', 'P07']

## Arreglo: generador_v3+reordenador (antes = generador_v3)

|                                                          | antes (generador_v3)   | después (generador_v3+reordenador)   |
|:---------------------------------------------------------|:-----------------------|:-------------------------------------|
| acierto@1                                                | 60% (12/20)            | 75% (15/20)                          |
| acierto@3                                                | 80% (16/20)            | 95% (19/20)                          |
| acierto@5                                                | 85% (17/20)            | 95% (19/20)                          |
| acierto@10                                               | 90% (18/20)            | 95% (19/20)                          |
| fidelidad                                                | 50% (8/16)             | 58% (11/19)                          |
| abstención (sin respuesta)                               | 80% (4/5)              | 80% (4/5)                            |
| abstención indebida                                      | 35% (7/20)             | 35% (7/20)                           |
| correctas (total)                                        | 12/25                  | 15/25                                |
| contestadas con cita localizada por el código            | 0/14                   | 0/14                                 |
| contestadas con cita casi literal (se muestra la exacta) | 3/14                   | 1/14                                 |

Arregladas: ['P01', 'P03', 'P06', 'P08'] · Regresión: ['P12']

## Arreglo: final_k5 (antes = generador_v3+reordenador)

|                                                          | antes (generador_v3+reordenador)   | después (final_k5)   |
|:---------------------------------------------------------|:-----------------------------------|:---------------------|
| acierto@1                                                | 75% (15/20)                        | 75% (15/20)          |
| acierto@3                                                | 95% (19/20)                        | 95% (19/20)          |
| acierto@5                                                | 95% (19/20)                        | 95% (19/20)          |
| acierto@10                                               | 95% (19/20)                        | 95% (19/20)          |
| fidelidad                                                | 58% (11/19)                        | 53% (10/19)          |
| abstención (sin respuesta)                               | 80% (4/5)                          | 80% (4/5)            |
| abstención indebida                                      | 35% (7/20)                         | 35% (7/20)           |
| correctas (total)                                        | 15/25                              | 14/25                |
| contestadas con cita localizada por el código            | 0/14                               | 0/14                 |
| contestadas con cita casi literal (se muestra la exacta) | 1/14                               | 2/14                 |

Arregladas: ninguna · Regresión: ['P03']

## Fallos del sistema final

| id   | tipo          | pregunta                                                                                                                                                           | sitio                                       |   rango_oro | top3                                 | chunk_citado   | motivo                        |
|:-----|:--------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------|------------:|:-------------------------------------|:---------------|:------------------------------|
| P05  | normal        | ¿Puedo llevar al examen de Matemáticas una calculadora que haga gráficas?                                                                                          | recuperado y mal respondido                 |           1 | doc02_v000 | doc08_v012 | doc09_v006 |                | el modelo dice NO CONSTA      |
| P10  | normal        | ¿Me vale el DNI del móvil para identificarme en el examen?                                                                                                         | recuperado y mal respondido                 |           1 | doc05_v000 | doc09_v002 | doc09_v007 |                | el modelo dice NO CONSTA      |
| P12  | normal        | Soy deportista de alto nivel y no puedo ir a la ordinaria por una competición. ¿Tengo que volver a matricularme para la extraordinaria y cuándo?                   | recuperado y mal respondido                 |           1 | doc12_v002 | doc12_v000 | doc12_v003 | doc12_v002     |                               |
| P14  | normal        | ¿Para qué sirve el profesor de apoyo que manda mi instituto a la PAU?                                                                                              | recuperado y mal respondido                 |           1 | doc04_v000 | doc13_v000 | doc18_v002 | doc04_v000     |                               |
| P16  | dificil       | Si llevo el móvil apagado en el bolsillo y no lo toco en todo el examen, ¿me pueden sancionar igualmente?                                                          | recuperado y mal respondido                 |           3 | doc11_v000 | doc08_v013 | doc05_v001 |                | el modelo dice NO CONSTA      |
| P17  | dificil       | ¿Dónde tengo que guardar el móvil durante un examen de la PAU y qué me pasa si me encuentran un dispositivo no autorizado?                                         | recuperado y mal respondido                 |           3 | doc08_v013 | doc11_v000 | doc05_v001 | doc11_v000     | cifra no respaldada: ['0']    |
| P18  | dificil       | Si pido revisión porque creo que me han sumado mal un punto, ¿me lo pueden corregir y luego acabar poniéndome menos nota que la que tenía?                         | recuperado y mal respondido                 |           3 | doc13_v009 | doc08_v021 | doc08_v020 |                | el modelo dice NO CONSTA      |
| P19  | dificil       | Aprobé asignaturas de la parte voluntaria en 2024. ¿Me sirven para pedir plaza en el curso 2026-2027? ¿Y en el 2027-2028?                                          | recuperado y mal respondido                 |           3 | doc16_v005 | doc14_v003 | doc20_v004 | doc16_v005     | cifra no respaldada: ['2025'] |
| P20  | dificil       | Tengo dislexia y tuve adaptaciones en Bachillerato. ¿Cuánto tiempo extra como máximo me pueden dar en cada examen de la PAU 2026 y hasta cuándo había que pedirlo? | no recuperado                               |          36 | doc13_v007 | doc17_v012 | doc15_v008 |                | el modelo dice NO CONSTA      |
| P25  | sin_respuesta | ¿Cuánto cuesta el crédito en primera matrícula del primer curso del Grado en Ingeniería Informática de la UPM?                                                     | recuperado y mal respondido (no se abstuvo) |         nan | doc15_v011 | doc15_v012 | doc17_v006 | doc15_v011     |                               |

## Reproducibilidad sin caché

5/5 respuestas regeneradas sin caché coinciden letra por letra (P01, P04, P09, P21, P24)

## Revisión a mano del sistema final

|                                       | valor   |
|:--------------------------------------|:--------|
| fidelidad (revisada a mano)           | 12/19   |
| abstención correcta (revisada a mano) | 4/5     |
| correctas de 25 (revisada a mano)     | 16/25   |

## Encoders

| sistema                               | acierto@1   | acierto@3   | acierto@5   | acierto@10   |   dimensión |   indexar (s) |
|:--------------------------------------|:------------|:------------|:------------|:-------------|------------:|--------------:|
| multilingual-e5-small                 | 60% (12/20) | 80% (16/20) | 85% (17/20) | 90% (18/20)  |         384 |          91.5 |
| multilingual-e5-base                  | 65% (13/20) | 85% (17/20) | 85% (17/20) | 90% (18/20)  |         768 |         271.6 |
| paraphrase-multilingual-MiniLM-L12-v2 | 25% (5/20)  | 45% (9/20)  | 60% (12/20) | 65% (13/20)  |         384 |          18.3 |
