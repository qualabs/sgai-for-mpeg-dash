# Tasks — reference-player-fixes

| id   | brief                                                                                     | status  | who   | plan | evidence |
| ---- | ----------------------------------------------------------------------------------------- | ------- | ----- | ---- | -------- |
| T-01 | `context/` dice lo que el líder decidió en N-1 a N-12, con las citas y hashes al día       | done | agent | —    | `tasks/T-01/README.md` |
| T-02 | Cada decisión tiene el test o vector que la cubre, visto fallar                           | done | agent | —    | `tasks/T-02/f1/README.md`, `tasks/T-02/f2/README.md` |
| T-03 | La referencia toma la lectura decidida en cada punto                                       | done | agent | —    | `tasks/T-03/README.md` |
| T-04 | La clase legacy es el dash.js fijado con el lineal de la 6ta                               | done | agent | —    | `tasks/T-04/README.md` |
| T-05 | Los vectores mal escritos dicen lo que dicta el texto                                     | done | agent | —    | `tasks/T-05/README.md` |
| T-06 | El formato dice capacidades por clase, la alternativa, los campos SHOULD y la media defectuosa | done | agent | —    | `tasks/T-06/README.md` |
| T-07 | Los 3 jobs inestables dan el mismo veredicto cargados que solos                           | done | agent | —    | `tasks/T-07/README.md` |
| T-08 | Los casos que tocó la fase y los controles lineales corrieron, con el antes y el después  | done | agent | —    | `tasks/T-08/battery.md`, `tasks/T-08/followup/README.md` |
| T-09 | El proyecto lee la guía IAB de la v2.0 final, fijada a un commit                          | done | agent | —    | `tasks/T-09/README.md` |
| T-10 | Cierre: REPORT.md (Mode D), LOG y validador                                               | in-progress | agent | —    | —        |

Lo común a todas: las decisiones están en `PHASE.md`, en `DESIGN.md` (N-1 a
N-12, Y-1 a Y-5, D-1 a D-7) y en sus ADR. El texto exacto de cada criterio
nuevo o cambiado está en la decisión de `DESIGN.md` que lo trae, y se copia de
ahí, sin reescribirlo. La batería es opt-in (ADR 0087) y se verifica 100% por
código: sin capturas; el runner devuelve un resumen y el detalle va a archivo.
Cada subagente toma una familia, no una task entera, y lee de este archivo sólo
el bloque de su task. `spec-source/sgai-spec.src.md`, `output/` y `dist/` no se
tocan; la fase no abre nada con el WG. Un commit por cambio, nada se pushea.
Temporales en `$XDG_RUNTIME_DIR/cto/`, los grandes en `~/.cache/cto-tmp/`; lo
que se levanta se baja por su PID. La copia primaria de la 6ta no entra al
repo: se citan oraciones.

---

## T-01 — `context/` dice lo decidido

- **Objective:** cada decisión que cambia `context/` está escrita ahí con el
  texto de `DESIGN.md`, y nada de lo que lee `context/` quedó desfasado.
- **What it must cover:**
  - `context/03`, criterios nuevos: R1.7 (N-5, con su nota y, después, la
    "Implementation note" de transiciones de N-8), R1.8 (N-6), R1.9 (N-9,
    SHOULD), R4.12 (N-7, a continuación de R4.6), R6.8 (N-3: "same URL at the
    same time" como regla del APS), R13.9 (N-3), R16.3 (N-12; R16.2 está
    retirado), R36.8 (N-2).
  - `context/03`, criterios cambiados: R4.5 (N-4), R12.5 (N-1, los
    rectángulos con su referencia a `v2.0.md` y la nota de que los videos de
    ejemplo son ilustrativos y el Frame de ejemplo mide ≈ 52% contra el 60% del
    texto), R13.1, R13.3, R13.8, R34.6 y R6.5 (N-3), R36.1 (N-2), R32.1 y la
    introducción de R16 (N-12, y la de R16 remite a R13.3), R40.9 (N-3).
  - `context/03`, tablas: R13.7 a "Retired identifiers" y fuera del índice de
    Interfaces (N-3); la fila nueva de "Deliberately open" (N-5, *Decided by
    MPEG*, "Recorded in" la ADR 0092) y "three rows" pasa a "four"; las filas del
    índice de Interfaces que pidan los criterios nuevos
    (`check-context-interfaces.py` lo dice).
  - `context/04`: UC-07 sólo legacy (N-11); UC-23 nuevo con su fila de
    cobertura (N-4); la variante `repeat` con imagen de UC-05 (N-12); las
    referencias a R13.7 en UC-06, UC-21 y UC-22 (N-3).
  - `context/06`: las referencias a R13.7 (:326, :354).
  - De T-09: la cita por línea de la v2.0 en R12.4 (03:817), re-fijando su
    regla en `bin/conformance/spec/pins.json` en el mismo pase; y la entrada
    "IAB CTV Ad Standard" de `context/99-glossary.md:129` ("flexible-ratio
    formats (8:1, 6:1, 1:4)"), que no está en la v2.0.
  - Fuera de `context/`: una nota fechada al pie de las ADR 0023 y 0025
    (R13.7); en `roadmap/major-build-v13`, el texto decidido de §3.1 y PLY-65
    (N-12), y que ya no espera el carrier de R13.7.
  - En el mismo commit que cada criterio: las oraciones que citan las reglas
    de `bin/conformance/spec/` (`pins.json`, `catalog.py`) y los
    `criterion_sha256` de los tests y vectores del criterio; un criterio nuevo
    entra al catálogo del nivel 2.
  - Restricciones: `context/` sigue autocontenido (CLAUDE.md); ninguna regla
    en `context/05`, que es informativo y no cambia (N-6). Depende de T-09
    para R12.5; el resto, sin dependencias.
- **Definition of done:** un commit por decisión con el porqué en el mensaje;
  después de cada uno, `check-normative-base`, `check-context-coherence`,
  `check-context-vocabulary`, `check-context-interfaces`, `check-behaviour.py`,
  `check-scenarios.py` y `check-dash-conformance.py --source spec-source` dan
  lo mismo que antes salvo lo que la decisión explica (salida antes/después en
  `tasks/T-01/`).
- **nivel de verificación:** alto. Es la premisa del v13: un texto mal
  escrito acá se construye entero arriba.
- **post-ejecución:** 2026-11-27, `test_check_context_interfaces` y
  `test_conformance_spec` contaban la fila de R13.7 del índice de Interfaces;
  bajados a 74 y a I-RES 31.
- **post-ejecución:** 2026-11-27, R4.12 quedó como primer criterio del Player
  de R4 y no a continuación de R4.6: la regla de `context/03` pone primero los
  de documento.

## T-02 — Un test por decisión

- **Objective:** cada decisión que obliga a un Player tiene un test de
  conducta o un vector que la juzga, y se lo vio fallar.
- **What it must cover** (esquema en `spec-source/behaviour/README.md`):
  - N-1: R12.5-1 y R27.1 sin el `[inferred]`.
  - N-2: R36.1-1 a -3 reescritos; un test de R36.8 (pausa resuelta después de
    la pausa: el cuadro pausado sigue, nada en blanco, y sin resolución a
    tiempo la pausa sigue sin aviso); UC-08 acepta el pedido al inicio de la
    sesión y sus tiempos de restauración se corrigen contra el texto.
  - N-3: seek atrás dentro del overlay re-despacha sin pedido nuevo; seek
    adelante dentro del rango; el negativo del borde; R13.3-4 sin la nota de
    que su lectura es del test; un test de R34.6 de seek atrás desde más allá
    del fin (entrada) contra uno desde adentro (no lo es); R6.5-3 pasa a ser
    una regla de documento del nivel 2 con su negativo, y R6.5-1/-2 se revisan;
    R13.7 sale de `catalog.py`, `pins.json`, `scenarios/README.md` y de los
    `missing_carrier` de UC-06, UC-21 y UC-22.
  - N-4: `R4.5-1` (lineal) y `R4.5-2` (overlay) con media real de 2,2 s
    declarada de 2 s, vistos fallar con la referencia mutada (fin en el `ended`
    del video, `useAppendWindow: false`); el vector de UC-23; R4.5 sale de
    `behaviour/index.yaml`.
  - N-5: `R1.7-1` (intervalo activo 100–130 s, aviso de 15 s,
    `@executeOnce="false"`: una ejecución y el principal sigue desde 100 s; seek
    a 90 s y se ejecuta otra vez al llegar a 100); visto fallar con el mutante
    del reset literal de QE; E2 pasa a este test.
  - N-6: `R1.8-1` (un aviso de 15 s con `complete` a los 15 s lo dispara);
    visto fallar con la referencia mutada para exigir el instante
    estrictamente antes del fin.
  - N-7: `R4.12-1` (un aviso de 8 s arrancado con la latencia del loop dispara
    `complete` a los 8 s); visto fallar con el mutante M1.
  - N-9: en UC-14 los campos que dependen de la alineación llevan `strength:
    should`; con la referencia mutada para arrancar el slate en su borde dan
    `SHOULD_NOT_MET` y no FAIL.
  - N-10: UC-14 y R40.6 reescritos con `element: alternative`.
  - N-11: `UC-07.yaml` sólo con `legacy`.
  - N-12: imagen de pausa con beacon a 2 s y el principal a 2x; `repeat` en
    dos pasadas o más, la última cortada al reanudar; secuencia de dos
    imágenes (beacons desde el render de cada aviso, `dismissAfter` desde el
    del primero); la variante de UC-05.
  - N-8 no tiene test (es una nota sin obligación).
  - De T-05: que la regla S-REF de `check-scenarios.py` valide el `scheme`
    de una oportunidad contra el fixture (hoy `urn:example:bogus` no da
    hallazgo), con su test y su negativo.
  - Depende de T-01, y de T-06 para N-4, N-9 y N-10.
- **Definition of done:** cada test nuevo o cambiado falla contra la
  referencia anterior o contra una mutación que viola la lectura, y pasa con
  la referencia de T-03; `check-behaviour.py` y `check-scenarios.py` en 0.
  Salidas en `tasks/T-02/`.
- **nivel de verificación:** alto. Un test que no puede fallar aprueba
  cualquier Player.
- **post-ejecución:** 2026-11-28, la variante `repeat` de UC-05 no se puede
  escribir en el formato (una variante no cambia lo que sirve el APS); la
  cubre R16.3-2 con los mismos números. La familia 2 se cortó por el límite de
  5 h de la cuenta y se retomó del árbol.

## T-03 — La referencia sigue lo decidido

- **Objective:** la referencia implementa cada lectura decidida, y su
  cabecera dice cuál.
- **What it must cover:**
  - N-2: `preResolvePause` precarga la pausa desde el inicio de la ventana; la
    cabecera de `sgai-nonlinear.js:70` deja de atribuirle a H.3 la otra
    lectura.
  - N-3: re-despacho en un seek interno (§5.10.2.4), sin re-resolver.
  - N-7: PRTA = PRT en reproducción normal, sin la tolerancia ad hoc de
    `sgai-linear.js:789`; R1.8-1 sigue en PASS.
  - N-9: el slate en su borde menos la demora del principal.
  - N-10: las superficies de una alternativa marcadas
    `data-sgai-element="alternative"`.
  - N-12: el slot de pausa no avanza con el `playbackRate` del principal
    (`sgai-nonlinear.js:717`); `repeat` abre una presentación nueva por
    pasada (`:1086`).
  - Sin cambio: N-1, N-4, N-5, N-6 (la referencia ya cumple).
  - De T-02 f1: en UC-14, con el slate alineado, el overlay se muestra 60–80 s
    pero el `complete` de la ventana no sale (ventana que abre en el primer
    cuadro de la alternativa, candidato tan largo como la ventana); y E2 de
    los vectores de borde quedó redundante con R1.7-1: sacarlo.
  - Entradas: `reference-player/src/`, sus vectores de borde E1–E18. Depende
    de T-02 (los tests se ven fallar antes, ADR 0085).
- **Definition of done:** los tests de T-02 pasan; E1–E18 pasan; los jobs de
  los criterios que tocó cada cambio dan el mismo veredicto que antes o mejor.
- **nivel de verificación:** alto. Es el juez de la batería.
- **post-ejecución:** 2026-11-28, los vectores de borde E1, E3–E18 se
  regeneraron con `alternative` (N-10 cambió la marca), sin cambiar ningún
  tiempo esperado; N-9 en dos pasos (la demora tal como se reproduce, no la
  objetivo de dash.js). La precarga de N-2 no la distingue ningún test con
  la máquina tranquila: es un MAY (R36.1), y sólo se ve en el log del módulo
  y bajo carga. R4.12-1 no falla en un Player con su propia tolerancia al
  final del aviso, que es conforme: mide el `complete`.

## T-04 — Legacy es un Player de la 6ta

- **Objective:** la clase `legacy` de la batería hace el lineal de la 6ta e
  ignora la extensión, como dice el glosario, y sus 18 FAIL dejan de medir al
  instrumento.
- **What it must cover:** D-1. El modo `legacy` del adaptador
  (`bin/players/adapters/sgai.js`) carga el esqueleto y `sgai-linear.js` con
  todo lo `svta` ignorado; si `sgai-linear.js` mezcla conducta `svta`, se
  separa con un interruptor, sin cambiar la conducta del modo `sgai`. Los
  jobs: UC-07 legacy ×2, UC-11, UC-14, UC-17, UC-22 `legacy`. El nivel 3a
  (`--players`) no cambia. Sin dependencias.
- **Definition of done:** los 6 jobs legacy en PASS; una mutación que carga la
  familia no lineal en legacy da FAIL en UC-11 legacy; una que quita el lineal
  da FAIL en los 6; la muestra de regresión del modo `sgai` igual que en T-08.
  ADR de D-1.
- **nivel de verificación:** alto. Cambia qué mide toda una clase.
- **post-ejecución:** 2026-11-27, UC-14 legacy sigue en FAIL en `selection` y
  `presentation`: el legacy ya presenta el slate (`requests` en PASS), y el
  vector lo escribe `shows: []`; lo cierra N-10 (T-06 y T-02). El `--help` de
  `check-dash-conformance.py` decía "legacy: the same dash.js without the
  module"; corregido. La ADR de D-1 es la 0100.

## T-05 — Vectores mal escritos

- **Objective:** los vectores dicen lo que dicta el texto, y los 29
  NOT_VERIFIABLE por oportunidad ambigua se pueden juzgar.
- **What it must cover:** D-3. UC-08 D1–D4 (`mid` en 75 000), UC-11 D1–D5 (los
  beacons de ClickThrough), el `scheme` de las oportunidades de UC-07, 08, 11 y
  17. Cada valor citando la línea de `context/04` o del anexo que lo dicta.
  Sin dependencias.
- **Definition of done:** los jobs tocados sin esos FAIL ni esos
  NOT_VERIFIABLE, y cada vector viejo visto fallar o quedar NOT_VERIFIABLE por
  lo que se corrigió; `check-scenarios.py` en 0.
- **nivel de verificación:** alto. Un vector escrito sobre la conducta de la
  referencia la aprueba por definición.
- **post-ejecución:** 2026-11-27, la fila de H.7 de la spec (src:4267) dice
  "5:25 / 65 s" donde H.4-1 da 5:15 / 55 s: va a la lista del v13 (T-10). Tres
  FAIL más por carga (UC-08 D1/D2 `presentation`, UC-17 D1 `beacons`), que
  pasan solos: van a T-07. `check-scenarios` no valida el `scheme` de una
  oportunidad (S-REF): va a T-02.

## T-06 — Formato por clase y presentación alternativa

- **Objective:** el formato puede decir lo que un UC pide por clase, una
  presentación alternativa que no es candidato (N-10), un campo SHOULD (N-9) y
  una media defectuosa a propósito (N-4).
- **What it must cover:** N-4: un override de la duración real de los
  segmentos por fixture en la generación de media
  (`bin/conformance/players.py`, hoy `-seg_duration` igual a lo declarado y
  duración entera divisora de 32 s), y una marca en el vector de "media
  defectuosa a propósito, documento conforme", distinta de `expect_red`. N-9: la
  marca `strength: should` por campo del vector, y el veredicto
  `SHOULD_NOT_MET` del comparador, contado aparte, con su negativo (el mismo
  desvío sin la marca da FAIL). D-2: `sends_capabilities` por clase (UC-13 D3/D4) y
  la capacidad de sesión del perfil de clase (UC-19 D1), en
  `spec-source/scenarios/schema.json`, `check-scenarios.py`,
  `bin/conformance/behaviour*.py`. N-10: `element: alternative` en esquema,
  adaptador, comparador. N-11: que `check-scenarios.py` pida sólo las clases
  que declara la fila de cobertura (con "—" en D1–D5, sólo `legacy`).
  Compatibilidad con los vectores que no usan nada de esto. De T-01: un pin
  que falta en `pins.json` para un criterio que `catalog.py` cita tumba los
  checks con KeyError y exit 1; tiene que ser exit 2. Sin dependencias.
- **Definition of done:** un fixture con segmentos reales de 2,2 s
  declarados de 2 s, medido (`ffprobe` de cada segmento); los 3 jobs de D-2
  sin esos FAIL; cada marca nueva con su test en `bin/` y su negativo; la
  suite de `bin/` en 0.
- **nivel de verificación:** alto. Es el instrumento con que se juzga todo.
- **post-ejecución:** 2026-11-27, N-10 se aplicó en la lectura angosta: un
  alternativo que no es List MPD es `alternative`; las Linked Periods de una
  List MPD siguen siendo candidatos (`ad`), porque el vector las identifica
  por candidato (tope, R4.5, tracking). La lectura amplia de ADR 0097 (todo
  lo que ejecuta un evento lineal heredado) pide reescribir todos los
  vectores lineales; queda consultada al líder.

## T-07 — Sin inestables

- **Objective:** R40.3-2 D1, R28.1-1 D1 [no-activation] y UC-12 D1, y los
  que encontraron T-05 (UC-08 D1/D2 `presentation`, UC-17 D1 `beacons`) y
  T-03 (UC-21 D3 `presentation`), dan el
  mismo veredicto con la máquina cargada que solos.
- **What it must cover:** D-4. Reproducir el FAIL (`--cpu-throttle N`, o carga
  propia bajada por su PID), encontrar dónde entra tiempo de pared en el reloj
  de presentación o en la referencia, y arreglarlo ahí. No se ensancha la
  tolerancia. Sin dependencias.
- **Definition of done:** con la condición que reproducía el FAIL sobre HEAD,
  esos jobs en PASS 3 de 3; un atraso real de 1 s inyectado sigue dando FAIL;
  la muestra de regresión igual.
- **nivel de verificación:** alto. Un reloj que perdona demasiado esconde
  atrasos reales.
- **post-ejecución:** 2026-11-28, arreglados en la causa: UC-21 D3 (un seek
  del principal es un stall, no una transición) y R40.3-2 D1 (el último
  cuadro del principal retenido mientras arranca la siguiente presentación es
  una transición, con el mismo tope de 1000 ms; el `delay` del APS corre en el
  reloj de sesión), los dos 3 de 3 bajo carga y el atraso de 1 s en rojo.
  UC-17 bajo 8 loops: la máquina a 3,4× menos que tiempo real hace vencer
  `@validFor` de verdad; la referencia hace bien. R28.1-1, UC-08 y UC-12 no se
  reprodujeron con ninguna condición: los vuelve a juzgar T-08. R40.3-2.yaml
  escribía la alternativa como `ad` (se le pasó a T-02): reescrito.

## T-08 — Los casos tocados y los controles

- **Objective:** hay una medición de lo que la fase tocó sobre el código
  final, comparable con la de la fase 11, y los controles lineales dicen que
  el cambio de la referencia no rompió lo demás.
- **What it must cover:** D-7. Los jobs de UC-05, 07, 08, 11, 14, 17, 22 y 23,
  R40.6 y todos los tests nuevos o cambiados de T-02; de control, UC-01, UC-02
  y los tests de criterio del lineal. Concurrencia 2, `uptime` al inicio y al
  final. Cada FAIL clasificado (referencia, test, norma, inestable) y lo
  inestable re-corrido solo dos veces; los `SHOULD_NOT_MET` contados aparte;
  los jobs que dejaron de existir (UC-07 D1–D5) contados como tales, no como
  PASS. El antes, de `phases/11-reference-player/tasks/T-09/final/`. Depende de
  T-01 a T-07 y de T-09.
- **Definition of done:** `tasks/T-08/battery.md` con el antes y el después
  por job y cada FAIL clasificado; cero FAIL de la referencia; los controles
  con el mismo veredicto que en la fase 11.
- **nivel de verificación:** alto. Es la medición que dice si la batería ya
  sirve de juicio.
- **post-ejecución:** 2026-11-28, la medición dio 2 FAIL en el control R4.8:
  su vector escribía como `ad` una alternativa no List MPD, y un barrido
  encontró otros cuatro igual (R20.1-7, R20.3-2, R30.2, R40.3-1). Los cinco
  corregidos (52 PASS), y la causa cerrada en el instrumento: S-REF marca un
  `ad` cuyo candidato vive en un MPD alternativo que no es List MPD (visto
  encontrar los cinco antes de corregirlos).

## T-09 — La guía IAB v2.0 final

- **Objective:** todo lo que el proyecto toma de la guía IAB sale de la
  versión final, en un commit fijo, y se puede citar por línea.
- **What it must cover:** D-6. El prompt del paso 5
  (`prompts/1-pre-spec/analyze-iab-ad-templates.prompt`) lee `v2.0.md` del repo
  `InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV` en
  un commit fijado (no la rama), con su skip por hash de entrada
  (`bin/step-inputs.py`) y `build-all.prompt` §Step 5 sin el "NEVER skips";
  `context-analysis/iab-ad-templates.md` regenerado. En `context/`: las citas
  de 03:789, 03:817, 03:1656, 03:1722 y `99-glossary.md:46` (buscar todas con
  `grep -rn -i "iab\|docs.google" context/`) pasan a v2.0 con fecha, commit y
  línea. Las ADR 0001, 0002 y 0004: una nota fechada al pie, sin tocar la
  prosa; si una decisión dejó de valer con la v2.0, ADR nueva que la
  supersede. `PROJECT.md` donde nombra el estándar. La guía de signaling de
  IAB y los códigos `pos` de AdCOM 1.0: buscar el término literal en todo
  `context/`, `spec-source/`, `context-analysis/` y `prompts/`, y escribir lo
  que se buscó y qué se encontró; si nuestro texto los toca, migrarlos igual.
  Sin dependencias; T-01 la necesita para N-1.
- **Definition of done:** el commit de IAB fijado en el prompt y en las
  citas; `step-inputs.py` dice que el paso 5 no tiene que correr dos veces
  seguidas con la misma entrada y sí al cambiar el commit (visto); los gates
  de `context/` en 0; `grep -rn "Dec 2025\|docs.google.com/document/d/17JX"`
  sobre `context/` y `prompts/` vacío, probado antes contra un archivo que lo
  tiene; la búsqueda de signaling y `pos` en `tasks/T-09/`.
- **nivel de verificación:** alto. Es fuente de requisitos: una cita que no
  dice lo que la v2.0 dice se construye entera en el v13.

## T-10 — Cierre

- **Objective:** la fase cerrada con su REPORT, y `major-build-v13` sabe lo que
  recibe.
- **What it must cover:** corre cuando las demás están `done` o `abandoned`.
  Mode D de `create-project`; la lista para el v13 (Y-1 a Y-5, los tests que
  esperan su carrier, y la fila de H.7 que contradice a H.4-1).
- **Definition of done:** `REPORT.md` con `closed:`, entrada en `LOG.md`,
  validador sin rojos nuevos.
- **nivel de verificación:** mínimo. Lo lee el líder.
