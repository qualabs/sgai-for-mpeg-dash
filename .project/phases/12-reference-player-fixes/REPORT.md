---
closed: 2026-11-28
---

# REPORT — fase 12, fixes de lo aprendido en la referencia

## 1. Resumen

La fase dejó lista la entrada del v13 y la batería de conducta en condiciones
de juzgar.

- **Norma.** El líder decidió de a una las doce cuestiones que dejó la fase 11
  (N-1 a N-12). `context/` las dice con el texto exacto del diseño:
  - criterios nuevos: R1.7, R1.8, R1.9, R4.12, R6.8, R13.9, R16.3 y R36.8;
  - cambiados: R4.5, R6.5, R12.4, R12.5, R13.1, R13.3, R13.8, la
    introducción de R16, R32.1, R34.6, R36.1 y R40.9;
  - retirado: R13.7;
  - en `context/04`: UC-07 sólo legacy, UC-23 nuevo y la variante `repeat`
    de UC-05;
  - una cuarta fila en "Deliberately open".

  Dos criterios valen para toda la fase y para lo que siga: donde DASH tiene
  un mecanismo nativo se usa, no se re-describe; y la fase no abrió nada con
  el WG.
- **Ya decidido.** Cinco hallazgos del REPORT de la 11 no eran decisiones
  abiertas. La v12.6 está 126 commits de `context/` atrás (anchor `924afcb`),
  y el v13 los absorbe (Y-1 a Y-5 de `DESIGN.md`).
- **La guía IAB** se lee de la v2.0 final, fijada al commit `1c3cfa6`, y el
  paso 5 se salta por hash de entradas.
- **La batería.**
  - La clase legacy es un Player de la 6ta: el dash.js fijado con la familia
    lineal de la referencia, sin lo `svta`.
  - El formato dice capacidades por clase, `alternative`, campos `should`
    con el veredicto `SHOULD_NOT_MET`, y media defectuosa a propósito.
  - Los vectores mal escritos se corrigieron contra el texto.
  - El reloj de sesión ya no cuenta como presentado un seek del principal ni
    el último cuadro retenido durante un cambio.
- **La referencia** sigue cada decisión.

**Medido** (`tasks/T-08/battery.md`): 166 jobs, los que la fase tocó más
controles lineales, a concurrencia 2 en 3 h 28 min. Dio 676 PASS, 2 FAIL, 13
NOT_VERIFIABLE (audio) y 3 NOT_APPLICABLE. Los 142 jobs que también corrieron
en la fase 11 pasaron de 505 PASS / 49 FAIL / 32 NV a 581 / 2 / 13. Los 2 FAIL
eran un vector con la alternativa escrita como `ad`; un barrido encontró
cuatro más. Los cinco quedaron corregidos (52 PASS), y una regla nueva de S-REF
los detecta. **Ningún FAIL de la referencia, ninguno inestable.**

## 2. Decisiones

ADR 0088 a 0106, `scope: phase-12`. De la 0088 a la 0099 son las decisiones de
norma N-1 a N-12, que tomó el líder entre el 2026-11-26 y el 27. De la 0100 a la
0106 son las de ejecución D-1 a D-7. D-7, la medición acotada del cierre, la
eligió el líder al aprobar el plan.

Decisiones de ejecución tomadas durante la fase, que cambian cómo se lee la
batería:

- **N-10 en lectura angosta, confirmada por el líder.** Sólo un MPD
  alternativo que no es List MPD es `alternative`. El `ad` de un vector es la
  identidad del candidato, no un juicio sobre el contenido
  (`tasks/T-06/README.md`).
- **El cuadro retenido es una transición (ADR 0103).** El último cuadro del
  principal retenido mientras arranca otra presentación cuenta como
  transición, con el tope de 1000 ms de un cambio en negro. Cuánto retiene un
  Player es implementación, como dijo el líder sobre N-2. Un atraso real de
  más de 1 s sigue siendo FAIL.
- **Un seek del principal es un stall,** no una transición.
- **`SHOULD_NOT_MET` no cambia el exit,** y se cuenta aparte.
- **R4.12 va primero entre los criterios del Player de R4,** no a
  continuación de R4.6. La regla del archivo pone primero los criterios de
  documento.
- **R16.3 incluye la línea continua del slot de pausa.** Los beacons cuentan
  desde el tramo de cada aviso y la demora de descarte desde el inicio del
  slot.
- **Fuera de alcance por implementación** (el líder): cuánto retiene el
  contenido un Player que resuelve en el PRT de un corte lineal.

## 3. Tasks

Las 10 `done`; ninguna abandonada. Lo que no estaba en el plan:

- **Los borradores `[DISCUSSION]` para el WG** salieron del plan antes de
  arrancar, cuando el líder decidió no abrir nada con el WG; las tasks
  siguientes se renumeraron.
- **T-02** se partió en dos familias. La no lineal se cortó por el límite de
  5 h de la cuenta y se retomó del árbol.
- **T-03** tuvo que regenerar los vectores de borde con `alternative` y sacó
  E2, redundante con R1.7-1.
- **T-07** sumó dos jobs inestables que encontraron T-03 y T-05, y una regla
  del reloj (el cuadro retenido) que no estaba prevista.
- **T-08** sumó el arreglo de cinco vectores y la regla de S-REF que los
  detecta.

## 4. Hilos abiertos

- **Para el v13:** la lista está en `roadmap/major-build-v13/DESIGN.md`
  ("Lo que recibe de la fase 12"):
  - lo que la v12.6 dice distinto de `context/`;
  - el texto decidido de §3.1 y PLY-65;
  - el anexo de R13.9;
  - la fila de H.7 que contradice a H.4-1;
  - los tests de Y-1 a Y-3, que esperan su carrier.
- **La fila "Decided by MPEG" de R1.7** no le llega a MPEG por ningún lado,
  porque la fase no abrió nada con el WG. Queda abierta sin dueño activo.
- **El formato no expresa una variante que cambie lo que sirve el APS.** Por
  eso la variante `repeat` de UC-05 la cubre R16.3-2 y no el vector del UC.
- **Sin test:**
  - un seek interno que cae en otro candidato de una secuencia, o sobre una
    forma de video (implementado en la referencia);
  - una presentación puesta en la página y descartada antes de su primer
    cuadro (sólo tests unitarios del reloj);
  - un MPD alternativo escrito como `background` o como candidato de un
    beacon (la regla nueva de S-REF no lo mira).
- **No reproducidos:** R28.1-1, UC-08 y UC-12, que la fase 11 vio inestables,
  no fallaron con ninguna carga probada ni en T-08.

## 5. Riesgos que se dieron

- **El límite de 5 h de la cuenta** cortó la familia no lineal de T-02. Se
  retomó del árbol, porque cada paso se commiteaba.
- **La carga ajena** (load de 2 a 14 sobre los 2 núcleos de la sesión) sigue
  en la máquina. Las reglas nuevas del reloj la absorben, y con carga extrema
  UC-17 vence `@validFor` de verdad.
- **No previsto: un cambio de marca (N-10) dejó vectores viejos que ningún
  check veía.** Se escaparon en tres tasks seguidas (T-02, T-07, T-08). Lo
  cerró una regla en el instrumento, no una revisión más.
- **No previsto: tests que no pueden fallar en un Player sobre dash.js.**
  - R4.5-1 no falla, porque dash.js recorta la media en el fin del Period.
  - La precarga de N-2 es un MAY.
  - R4.12-1 no falla contra un Player con su propia tolerancia.

  Lo dicen sus cabeceras y `tasks/T-03/README.md`.

## 6. Recomendaciones

- **Correr el v13** (`major-build-v13`): esta fase era su dependencia.
- **Después del v13:**
  - escribir los tests de las mitades con carrier nuevo (Y-1 a Y-3);
  - volver a medir la batería entera una vez, en una máquina sin carga
    ajena, porque esta fase midió sólo lo que tocó (D-7).
- **Cuando una decisión cambie una marca del instrumento**, que el mismo
  cambio traiga la regla que detecta los vectores viejos, no sólo la
  corrección de los que se encontraron.

## 7. Correcciones post-ejecución

`grep -n "post-ejecuci" TASKS.md`: 9 líneas en 7 tasks.

| Task | Corrección |
|---|---|
| T-01 | dos tests contaban la fila de R13.7 del índice; R4.12 ubicado como primer criterio del Player |
| T-02 | la variante `repeat` de UC-05 no se puede escribir en el formato; se cortó por el límite de la cuenta |
| T-03 | vectores de borde regenerados con `alternative`; N-9 en dos pasos; límites de tres tests |
| T-04 | UC-14 legacy pendiente de N-10; un `--help` desactualizado |
| T-05 | hallazgos repartidos (H.7, tres inestables, S-REF sin `scheme`) |
| T-06 | N-10 en lectura angosta |
| T-07 | lo que se arregló y lo que no se reprodujo; R40.3-2 con la marca vieja |
| T-08 | cinco vectores con la marca vieja, y la regla que los detecta |

Leído como medición: T-02 y T-06, con la marca de N-10, dejaron vectores
viejos que aparecieron en T-07 y en T-08. Las verificaciones de esas tasks
miraron sólo los ids que cada una tocaba, y ningún check miraba la marca.
Las demás líneas registran hallazgos repartidos o desvíos del plan, no
trabajo que tuvo que rehacerse.

## 8. Revisión de documentación

- **`description` de `PHASE.md`:** reescrita con lo que la fase resultó y lo
  medido.
- **`docs/arc42/`:** el proyecto no tiene. La arquitectura de la referencia
  está en las cabeceras de sus módulos, y T-03 las actualizó con cada
  lectura.
- **El resto de `docs/`:** no existe.
- **`README.md`:** no cambia. Describe la batería opt-in y cómo correrla, y
  nada de eso cambió. Busqué `legacy`, `population` y `IAB`: la única
  coincidencia es la mención del catálogo IAB entre los análisis pre-spec, que
  sigue siendo verdad.
- **`CLAUDE.md` del proyecto:** no cambia. Su descripción de
  `check-scenarios`, `check-behaviour`, `step-inputs` y el nivel 3a sigue
  siendo verdad. Ninguna línea fija la población ni qué es el Player legacy
  de la batería; busqué `without the module`, `76` y `NEVER skip`.
- **`SETUP.md`:** no cambia. La media defectuosa usa el ffmpeg que ya pedía,
  y el test que la mide trae su propio parser.
- **Documentos vivos que la fase sí corrigió:**
  - `spec-source/scenarios/README.md`: los campos nuevos, las reglas S-REF y
    el reloj;
  - `spec-source/behaviour/README.md`;
  - `prompts/README.md` y `build-all.prompt` (el paso 5);
  - el `--help` de `check-dash-conformance.py`, `check-scenarios.py` y
    `check-behaviour.py`;
  - `reference-player/test/edges/README.md`;
  - `roadmap/major-build-v13/DESIGN.md`.
- **`.project/knowledge/`:** no existe y no hizo falta.
- **`CLAUDE.md` y `knowledge/` de la raíz:** no cambian; nada de la fase vale
  para todo el repo.
- **Las tasks de la fase:** los README de `tasks/` están escritos como
  informes en pasado, con sus comandos y salidas. Ninguno se lee como
  instrucción vigente, así que no llevan nota de registro.
