# T-01 — `context/` dice lo decidido: evidencia

2026-11-27. Las decisiones N-1 a N-12 de `DESIGN.md` escritas en `context/`,
un commit por decisión, con las citas del nivel 2 y los hashes en el mismo
commit. N-10 no tiene commit: la spec no cambia (sólo formato y referencia,
T-03/T-06).

| Commit | Decisión |
|---|---|
| `38bfa1f` | N-1: R12.5 con los rectángulos por token, cita a la v2.0 fijada y las dos notas |
| `e0d4d30` | N-2: R36.1 (offset cero = piso del pedido), R36.8 nuevo |
| `bc49e84` | N-3: R13.1, R13.3, R13.8, R13.9 nuevo, R13.7 retirado, R34.6, R6.5, R6.8 nuevo, R40.9, intro de R16; UC-06/21/22, `context/06`; notas en ADR 0023/0025; roadmap v13 línea 14 |
| `838ea78` | N-4: R4.5, UC-23 y su fila de cobertura |
| `6a9f36f` | N-5: R1.7 con su nota; cuarta fila de "Deliberately open" (ADR 0092) |
| `6f9c270` | N-6: R1.8 con su nota |
| `56505c8` | N-7: R4.12 con su "Implementation note" |
| `5008514` | N-8: la "Implementation note" de transiciones bajo R1.7 |
| `f2f2251` | N-9: R1.9 (SHOULD) |
| `cc0d694` | N-11: UC-07 sólo del Player legacy |
| `ff657fc` | N-12: intro de R16, R16.3 nuevo, R32.1 `repeat`, variante `repeat` de UC-05; §3.1 y PLY-65 en el roadmap v13 |
| `f291e19` | De T-09: R12.4 cita la v2.0 por línea; entrada del glosario sobre la guía IAB |

## 1. El texto decidido está, palabra por palabra

`check-decided-text.py` (en esta carpeta) saca de `DESIGN.md` los 7
blockquotes de "Decisiones de norma" y las 9 citas `*"…"*` que el diseño da
como texto nuevo, normaliza espacios y busca cada una como substring del
destino (`context/03`, `context/04` o el roadmap v13).

```
$ python3 .project/phases/12-reference-player-fixes/tasks/T-01/check-decided-text.py
FOUND   03      blockquote                               **R4.5** (Player): When the media of an accepted candidate runs longer…
FOUND   04      blockquote                               ### UC-23 — A third-party ad whose media runs longer than declared **S…
FOUND   03      blockquote                               **R1.7** (Player): An insertion does not trigger itself again: resumin…
FOUND   03      blockquote                               **R1.8** (Player): An event at the end of its Period still fires: an o…
FOUND   03      blockquote                               **R4.12** (Player): In normal playback an event counts as executed at …
FOUND   03      blockquote                               Implementation note: every transition, into an ad and back to the prim…
FOUND   03      blockquote                               **R1.9** (Player): When the alternative is a live presentation, the Pl…
FOUND   03      R36.1: sale #2                           An offset of zero means the window may be resolved from its start, nev…
FOUND   03      R36.8 nuevo (Player): #1                 When a pause opportunity is resolved after the pause, the Player MUST …
FOUND   03      R13.1: sale #2                           The Player dispatches them as the base specification dispatches callba…
FOUND   03      R13.3 queda en lo que DASH no define: #1 A trim, a dismissal or a resume ends the ad's presentation timeline at…
FOUND   03      R34.6 suma sólo: #1                      A seek whose origin and destination both lie inside the window's range…
FOUND   03      R13.9 nuevo (spec document): #1          The specification MUST include an informative annex on reading the bea…
FOUND   04      escribe así: #1                          **Legacy Player** — executes the break with its base semantics (§5.16)…
FOUND   03      R32.1 `repeat` suma #1                   each pass is a new presentation of each candidate, and its beacons fir…
FOUND   roadmap Spec §3.1, la parte de pausa, pasa a: #1 For a pause slot it is the timeline of the pause ad itself, which adva…
16/16 decided texts found verbatim
exit 0
```

Visto fallar: una copia de `context/` con una palabra plantada en R36.8.

```
$ diff context/03-requirements.md $PLANT/03-requirements.md
1558c1558
<     an ad begins rendering, and MUST NOT cover it with a blank or loading
---
>     an ad begins rendering, and MUST NOT cover it with a blank or a loading
$ python3 …/check-decided-text.py --context $PLANT | grep -v '^FOUND'
MISSING 03      R36.8 nuevo (Player): #1                 When a pause opportunity is resolved after the pause, the Player MUST …
15/16 decided texts found verbatim
exit 1
```

Lo que salió ya no está (el único hit es la fila de retirados, que tiene que
estar, y muestra que el grep encuentra):

```
$ grep -n 'resolved only when\|MUST fire when the presentation of its ad\|R13\.7\|are one beacon and fire once\|fire the slot-start beacon again\|ceases firing\|enforce the cap against actual length\|flexible-ratio\|three rows above' context/*.md
context/03-requirements.md:3033:| R13.7 | R13.9 |
```

## 2. El texto que escribí yo (para revisar)

Donde el diseño describe el cambio sin dar la frase:

- **R12.5**: la tabla (x, y, ancho, alto en % del viewport) con primario y
  aviso por token, el párrafo "Where each value comes from" (área con
  relación de aspecto conservada, √0,60 = 77,46, √0,25 = 50, posiciones por
  el nombre del token y la línea 125), el Reference en el formato de T-09
  (líneas 120, 121 y 125) y las dos notas (videos ilustrativos; Frame ≈ 52%
  contra el 60%). El L-shape upper-right y el double box con fondo no tienen
  número en N-1: salen por simetría (22,54, 0, 77,46, 77,46) y son los que ya
  usa R12.5-1.
- **R13.1**: con la frase sale también su cola *", which is how the ADS's
  schedule is executed"*, que colgaba de ella.
- **R13.8**: *"The specification defines which beacons the Player fires, and
  MUST NOT define how the beacons received are interpreted."*
- **R6.5**: sale entera la oración *"Within a candidate, beacons sharing an
  `@id`, or the same URL at the same presentation time, are one beacon and
  fire once."*
- **R6.8** (APS): *"Within a candidate, the APS MUST NOT emit two beacons
  with the same URL at the same presentation time."*
- **R34.6**: *"a seek back from beyond its end"*; *"(R13, R42)"*.
- **R40.9**: *"…a second time; the beacons of the suspended form are
  R13.3's."*
- **Intro de R16**: *"…dismisses any active pause-ad form immediately; its
  beacons are R13.3's."* y la frase de cierre *"A pause ad with no media
  timeline of its own is timed on one the Player gives it, which advances
  while the ad is on screen even though the primary content is paused
  (R16.3)."*
- **R16.3** (Player): *"A pause ad with no media timeline of its own (an
  image, an HTML document) gets one from the Player: it starts at zero when
  the ad is first rendered and advances at the rate of the wall clock while
  the ad stays on screen, whatever the playback speed of the primary
  content. Its beacons (R13.1) and the dismissal delay (R35.2) are measured
  on the pause slot's timeline, which is one and continuous: it starts at
  zero when the slot's first ad begins rendering and runs on through the
  sequence of candidates (R7.1) and every pass of `repeat` (R32.1), each ad
  occupying a stretch of it that advances with its media or, with none, with
  the wall clock. An ad's beacons are measured from the start of its
  stretch; the dismissal delay, from the start of the slot."*
- **UC-05**, variante `repeat`: una imagen de 30 s con beacons a 0, 15 y
  30 s, pausa de 70 s, tres pasadas, la tercera cortada a los 10 s (sólo el
  beacon de 0 s); D1, D3, D4; D2 y D5 saltean.
- **UC-06/21/22**: salen las frases de los beacons de slot.
- **UC-07**: *"**Expected behavior** of the **Legacy Player** (uniform
  across device classes D1..D5; a Player of this specification facing the
  same constructs is UC-17's subject):"*; fila de cobertura D1–D5 "—".
- **UC-23**, fila de cobertura: *"Timing | each ad ended at its declared
  duration; the next starts on time | same | same | same | same"*.
- **"Deliberately open"**, fila de R1.7 (texto de "Why it is open" mío;
  *Decided by MPEG*, ADR 0092) y "three rows" → "four rows".
- **"Retired identifiers"**: `| R13.7 | R13.9 |`.
- **R12.4**: *"…25% of the frame, v2.0 line 136; … 60% of the frame, v2.0
  line 121"*. Líneas verificadas contra el commit fijado (`gh api …?ref=1c3cfa6…`,
  sha256 `073858d9…`, el de T-09).
- **Glosario**: "IAB CTV Ad Standard" (8:1, 6:1, 1:4, que la v2.0 no tiene)
  pasa a "IAB CTV Ad Format Guidelines", fijada como en *Overlay*. Ningún
  otro archivo usaba el término viejo.

**Una línea del plan que no seguí:** R4.12 no va "a continuación de R4.6".
"How requirements are written" de `context/03` pone primero los criterios
de documento y después los de conducta, y R4.6, R4.7, R4.8 y R4.11 son de
documento; R4.12 (Player) va primero entre los de conducta, antes de R4.2.

## 3. Los instrumentos ven la cita vieja antes de re-fijarla

Cada decisión: editar `context/`, correr los gates (salen `2`), re-fijar,
correr otra vez. Ejemplos verbatim:

```
# N-1, antes de re-fijar
CANNOT TELL	level 2: rule R12.5: the text of R12.5 changed since the rule was written; re-read it and re-pin
B-HASH	R12.5-1.yaml	criterion_sha256 a6d320b9a5bf… is not R12.5's 212bca59564e…: the criterion changed
# N-2, criterio nuevo sin regla
CANNOT TELL	level 2: criterion R36.8 of context/03 has no rule
# N-3
CANNOT TELL	level 2: rule R13.7 cites R13.7, retired in context/03 (content now in R13.9)
CANNOT TELL	level 2: criterion R13.9 of context/03 has no rule
CANNOT TELL	level 2: criterion R6.8 of context/03 has no rule
S-HASH	UC-06	uc_sha256 f0d573d224ba… is not the section's c66a661f3cb3…: the UC changed
# N-8 (sólo cambia R1.7)
CANNOT TELL	level 2: rule R1.7: the text of R1.7 changed since the rule was written; re-read it and re-pin
# T-09
CANNOT TELL	level 2: rule R12.4: the text of R12.4 changed since the rule was written; re-read it and re-pin
```

Re-fijado con `criteria.pin_entry()` (el helper que define `criteria.py`),
una regla por vez después de releer su razón; ninguna razón cambió. Los
`criterion_sha256` se copiaron de `check-behaviour.py criterion R<n>.<m>`.

## 4. Gates, antes y después de cada commit

Exits en orden: normative-base, coherence, vocabulary, interfaces,
check-behaviour, check-scenarios, `check-dash-conformance --source`.

```
antes          0 0 0 0 0 0 1  population 76  FAIL 6 NV 273
N-1            0 0 0 0 0 0 1  population 76  FAIL 6 NV 273
N-2            0 0 0 0 2 0 1  population 77  FAIL 6 NV 274
N-3            0 0 0 0 2 2 1  population 77  FAIL 6 NV 275
N-4            0 0 0 0 2 2 1  population 77  FAIL 6 NV 275
N-5            0 0 0 0 2 2 1  population 78  FAIL 6 NV 276
N-6            0 0 0 0 2 2 1  population 79  FAIL 6 NV 277
N-7            0 0 0 0 2 2 1  population 80  FAIL 6 NV 278
N-8            0 0 0 0 2 2 1  population 80  FAIL 6 NV 278
N-9            0 0 0 0 2 2 1  population 81  FAIL 6 NV 279
N-11           0 0 0 0 2 2 1  population 81  FAIL 6 NV 279
N-12           0 0 0 0 2 2 1  population 82  FAIL 6 NV 280
T-09           0 0 0 0 2 2 1  population 82  FAIL 6 NV 280
```

- Los 4 gates de `context/` siguen en 0. Interfaces: 75 → 74 filas (sale la
  de R13.7), 36 → 37 retirados. Coherence: 296 → 305 identificadores.
- `--source`: los mismos 6 FAIL (R12.1a ×3, R34.1a, R34.9a, R13.6a) y PASS
  1201. NOT_VERIFIABLE +7 = +R36.8, +R13.9, +R6.8, −R13.7, +R1.7, +R1.8,
  +R4.12, +R1.9, +R16.3.
- `check-behaviour` en 2 y `check-scenarios` en 2, por lo que se deja a T-02
  a propósito (abajo). Salida final:

```
B-HASH	R13.3-4.yaml	criterion_sha256 e4f44c899c67… is not R13.3's 053894d19cbd…: the criterion changed
B-HASH	R36.1-1.yaml	criterion_sha256 79148b5e0f6f… is not R36.1's e0f52dd77774…: the criterion changed
B-HASH	R36.1-2.yaml	(ídem)
B-HASH	R36.1-3.yaml	(ídem)
B-HASH	R6.5-1.yaml	criterion_sha256 3e3278cc0bd3… is not R6.5's cd1bb1389da3…: the criterion changed
B-HASH	R6.5-3.yaml	(ídem)
B-HASH	R4.5	criterion_sha256 76fae32053f4… is not R4.5's 8d0d47a9e9ce…: the criterion changed
B-COVER	R1.7 / R1.8 / R1.9 / R4.12 / R16.3 / R36.8	no test and no entry in index.yaml
exit 2

S-HASH	UC-05, UC-06, UC-07, UC-21, UC-22	the UC changed
S-CARRIER	UC-06, UC-21, UC-22	R13.7 is not a requirement or criterion of context/03
S-COVER	UC-07	outcome for class D1..D5, which UC-07 does not state
S-COVER	UC-23	no vector (classes stated: D1, D2, D3, D4, D5, legacy)
22 vectors of 23 use cases; 14 findings; without a vector: UC-23
exit 2
```

## 5. Para T-02

**Hash dejado viejo a propósito** (la expectativa o la razón cambia; poner
el hash diría que alguien lo releyó):

- R36.1-1, -2, -3 (N-2: offset cero resuelve desde el inicio).
- R13.3-4 (N-3: su nota dice que la lectura del borde es del test; ahora es
  de R13.3).
- R6.5-1 (su candidato 1 lleva dos eventos con la misma URL a 1 s y espera
  uno: ese documento ahora viola R6.8) y R6.5-3 (de-duplicación por URL).
- `behaviour/index.yaml`, entrada R4.5: su razón ("no conforming document
  … cannot be exercised") ya no vale; N-4 la reemplaza por R4.5-1/-2.
- UC-05 (le falta la variante `repeat`), UC-06/21/22 (`missing_carrier`
  de R13.7), UC-07 (sólo `legacy`), UC-22 además cambió de hash porque UC-23
  quedó después y su línea en blanco final pasó a ser de UC-22.

**Criterios nuevos sin test**: R1.7, R1.8, R1.9, R4.12, R16.3, R36.8 (en la
población); UC-23 sin vector. R13.9 (prosa) y R6.8 (APS) no entran a la
población.

**Headers con citas viejas** (no afectan el veredicto): R34.6 y R34.6-2 citan
*"a seek back to a point before its end"*; R12.5-1 y R27.1 llevan el
`[inferred]` que N-1 saca.

**Hash actualizado** (expectativa igual): R12.5-1..4, R13.1, R13.3-1..3,
R34.6, R34.6-2, R34.6-3, R40.9-1..3, R6.5-2, R32.1-1..3 (R32.1-1 ya espera
el beacon una vez por pasada).

## 6. Suite `bin/test_*.py`

Con `uv run … --with lxml==6.1.3 --with pyyaml==6.0.3 --with jsonschema==4.25.1`
(SETUP.md). Antes: las 30 en 0. Después: 26 en 0 y 4 en 1, las cuatro
explicadas:

```
1 bin/test_check_behaviour.py          FAILED (failures=43)  extra finding en el árbol real: B-HASH R4.5 (index.yaml)
1 bin/test_check_context_interfaces.py FAILED (failures=1)   'OK: 75 index rows' not found in 'OK: 74 index rows …'
1 bin/test_check_scenarios.py          FAILED (failures=32)  extra findings en el árbol real: S-HASH UC-05, S-COVER UC-23
1 bin/test_conformance_spec.py         FAILED (failures=1)   {'I-RES': 31} != {'I-RES': 32}
```

- `test_check_context_interfaces` y `test_conformance_spec` cuentan las filas
  del índice de Interfaces (75 / I-RES 32): N-3 sacó la de R13.7. Son tests
  que siguen una población a propósito; se actualizan a 74 / 31 (no son de
  T-01).
- `test_check_behaviour` y `test_check_scenarios` corren sus mutaciones sobre
  el árbol real y esperan que esté limpio: fallan por los hashes que esta task
  deja viejos para T-02 (sección 5). Vuelven a 0 cuando T-02 escriba los tests y
  vectores.
