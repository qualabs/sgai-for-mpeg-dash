# T-09 — La guía IAB v2.0 final: evidencia

2026-11-27. Todo lo que el proyecto toma de la guía IAB sale ahora de
`v2.0.md` del repo `InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV`
**fijado al commit `1c3cfa68c11db238de1ca91691a6d713c8b54a93`**, citado por línea.

Commits: `6342914` (citas de `context/`), `cec6139` (paso 5: prompt,
`build-all`, `step-inputs.py` y su test), `42345d9` (mirror y su manifiesto) y
`72f9f0d` (notas de ADR 0001/0002/0004 y `PROJECT.md`).

## 1. El commit fijado

```
$ gh api 'repos/InteractiveAdvertisingBureau/Ad-Format-Guidelines-for-Digital-Video-CTV/commits?path=v2.0.md' --jq '.[] | [.sha, .commit.committer.date, .commit.message] | @tsv'
1c3cfa68c11db238de1ca91691a6d713c8b54a93	2026-06-22T18:25:27Z	Update v2.0.md
087e3142829103ef373e9c7d8459dd17e37783d5	2026-06-22T18:19:33Z	Update v2.0.md
ebcdc1f0a44556ffb309ef9a4adce49d82c8e4ba	2026-06-16T17:48:43Z	Update v2.0.md
... (6 más, hasta d8e4c59 "Create v2.0.md", 2026-06-16)
$ gh api ".../contents/v2.0.md?ref=1c3cfa68c11db238de1ca91691a6d713c8b54a93" --jq .sha
0061ff5020df7b3c092546c135d52bc31f77a2c3
$ gh api ".../contents/v2.0.md?ref=main" --jq .sha
0061ff5020df7b3c092546c135d52bc31f77a2c3
```

`1c3cfa6` es el último commit que toca `v2.0.md`; la punta de `main` hoy
(`4aace08`, 2026-07-20, cambia sólo `Signaling-Implementation-Guidelines.md`)
tiene el mismo blob. El repo no tiene tags ni releases. Se fija el commit del
archivo, no la punta. El archivo leído: 486 líneas, sha256
`073858d912bb8d978644a9db23eaf8aa90274c8527742c5bb78f238c652adad8`.

**"Final 2026-07-22"**, verificado en la landing de IAB
(`iabtechlab.com/standards/ctv-ad-portfolio/`, "Last updated: July 22, 2026"):
*"This led to the need for a second round of public comment that open until
July 16, 2026, and finalized on July 22, 2026. Access the Ad Format Guidelines
for Digital Video and CTV (Final)"*; el link apunta al repo de GitHub.

**Las líneas del despacho, contra el commit fijado** (coinciden):

| Línea | Contenido (inicio) |
|---|---|
| 120 | `\|Creative Type \| Display / Static, Video / Animated, For scaling purposes, … underlay format … 1920 x 1080 … cutout` |
| 121 | `\|Creative Size \| <b>L-Shape</b> - The content will take up 60% of the 1920 x 1080 screen. … <b>Frame</b> … 60% … <b>Double Box Video</b> - Each box (the content and the ad) will take up 25% …` |
| 125 | `\|Placement \| <b>L Shape</b> - This format generally takes an "L" shape …` |

Otras que se citan: 58-70 (CTV Ad Portfolio), 124 (Sound del squeezeback),
136 (Creative Size del Overlay: Corner 25%, Lower Third 30%).

## 2. Qué cambió, por archivo

| Archivo | Cambio |
|---|---|
| `context/03-requirements.md` | Reference de R12 (era el Google Doc "live link"), R26 (era "public comment, Dec 2025 … pp.12-13") y R27 (era "… p.12"): v2.0, fecha, commit, líneas y URL al commit |
| `context/99-glossary.md` | Entrada *Overlay*: el Google Doc pasa a v2.0 con commit, líneas 58-70 y URL |
| `prompts/1-pre-spec/analyze-iab-ad-templates.prompt` | Lee `v2.0.md` al commit fijado (`gh api … ?ref=<commit>`, blob chequeado); Skip if por `step-inputs.py`; columna de fuente con líneas; tag `[GROUNDED_BY=iab-v2.0@1c3cfa68c11d]` |
| `prompts/build-all.prompt` | Step 5: sin "NEVER skips"; `check` → skip, si no corre y hace `record` sólo con lectura fundada; línea del resumen `[BUILT\|SKIPPED]` |
| `bin/step-inputs.py` | Paso `analyze-iab-ad-templates`: entradas el prompt (lleva el pin) y `context/03-requirements.md` (el mapping lee R12 y OOS-9) |
| `bin/test_step_inputs.py` | Test nuevo: mismo pin dos veces → fresh; pin movido → stale nombrando el prompt |
| `context-analysis/iab-ad-templates.md` (+ `.inputs.sha256`) | Regenerado desde el commit fijado; misma estructura y mismo "Mapping to spec chapter 3" |
| `.project/decisions/0001`, `0002`, `0004` | Nota fechada al pie; prosa intacta. Ninguna decisión deja de valer (0001 pierde sólo la consecuencia "follows automatically") → sin ADR nueva |
| `.project/PROJECT.md` | "Relevant standards": la guía v2.0 fijada en lugar de "IAB CTV Ad Standard — flexible-ratio formats (8:1, 6:1, 1:4)" |

**El mapping no cambia lo que `context/` exige**: el portfolio v2.0 tiene las
mismas siete entradas, y Overlay/Squeezeback las mismas ubicaciones y cotas
(25%, 30%, 60%, 60%, 25%). Diferencias de la v2.0 llevadas al mirror: Menu Ad
suma relaciones 3.88:1 y 4:1 al Headline Banner; In Scene admite video; la
grafía "Screensaver Ad" (OOS-9 de `context/03` dice *Screen Saver Ad*: mismo
formato, se anota en el mirror y no se toca el requisito).

**R12.4 (03:817) no se reescribió.** Agregarle la cita por línea cambió su
texto y `check-behaviour.py` salió `2`:

```
CANNOT TELL	level 2: rule R12.4: the text of R12.4 changed since the rule was written; re-read it and re-pin
```

El pin está en `bin/conformance/spec/pins.json`, fuera del alcance de T-09.
Se revirtió esa edición (R12.4 dice "the IAB CTV Ad Format Guidelines" y la
fuente fijada está en el Reference de R12, unas líneas arriba) y
`check-behaviour.py` volvió a `0`.

## 3. El grep del borrador, visto encontrar antes de dar 0

Antes de los cambios, en el repo:

```
$ grep -rn "Dec 2025\|docs.google.com/document/d/17JX" context/ prompts/
context/99-glossary.md:46:  https://docs.google.com/document/d/17JXFhHWWX1SVD3s2vMTMO-bvvj9XXK5e
prompts/1-pre-spec/analyze-iab-ad-templates.prompt:5:https://docs.google.com/document/d/17JXFhHWWX1SVD3s2vMTMO-bvvj9XXK5e
context/03-requirements.md:789:  https://docs.google.com/document/d/17JXFhHWWX1SVD3s2vMTMO-bvvj9XXK5e
context/03-requirements.md:1657:  and CTV" (public comment, Dec 2025). "Double Box Video + Background",
context/03-requirements.md:1723:  and CTV" (public comment, Dec 2025). "Squeezeback", p.12.
exit 0
```

Después, sobre una copia de `context/` y `prompts/` con una línea plantada, y
sobre el repo:

```
# planted: a copy of context/ and prompts/ with one planted line
$ (cd $PLANT && grep -rn "Dec 2025\|docs.google.com/document/d/17JX" context/ prompts/)
context/99-glossary.md:222:  (public comment, Dec 2025)
exit 0
# the repository
$ grep -rn "Dec 2025\|docs.google.com/document/d/17JX" context/ prompts/
exit 1
```

## 4. `step-inputs.py`: salta con la misma entrada, corre al mover el pin

En el repo, con el mirror regenerado:

```
$ python3 bin/step-inputs.py check analyze-iab-ad-templates   # before any record
exit 2: no output or no manifest for analyze-iab-ad-templates: cannot tell, run it
exit 2
$ python3 bin/step-inputs.py record analyze-iab-ad-templates
recorded 2 inputs in context-analysis/iab-ad-templates.md.inputs.sha256
exit 0
$ python3 bin/step-inputs.py check analyze-iab-ad-templates   # 1st, same input
fresh: analyze-iab-ad-templates — 2 inputs as recorded; skip
exit 0
$ python3 bin/step-inputs.py check analyze-iab-ad-templates   # 2nd, same input
fresh: analyze-iab-ad-templates — 2 inputs as recorded; skip
exit 0
$ sed -i "s/1c3cfa68c11db238de1ca91691a6d713c8b54a93/4aace086bfad35e89d23668bcd2a33b54311c386/g" prompts/1-pre-spec/analyze-iab-ad-templates.prompt   # move the pin
$ python3 bin/step-inputs.py check analyze-iab-ad-templates
stale: analyze-iab-ad-templates — 1 input(s) moved:
  changed: prompts/1-pre-spec/analyze-iab-ad-templates.prompt
exit 1
$ cp <backup> prompts/1-pre-spec/analyze-iab-ad-templates.prompt   # pin restored
$ python3 bin/step-inputs.py check analyze-iab-ad-templates
fresh: analyze-iab-ad-templates — 2 inputs as recorded; skip
exit 0
```

El test nuevo (`test_iab_same_pin_skips_moved_pin_runs`), visto fallar con
una mutación (el prompt sacado de las entradas del paso, en una copia):

```
$ python3 $MUT/bin/test_step_inputs.py StepInputs.test_iab_same_pin_skips_moved_pin_runs
AssertionError: 0 != 1
Ran 1 test in 0.010s
FAILED (failures=1)
$ python3 bin/test_step_inputs.py
Ran 8 tests in 0.089s
OK
```

## 5. Gates de `context/`, antes y después

| Gate | Antes | Después |
|---|---|---|
| `bin/check-normative-base.py` | exit 0 — `OK: ISO/IEC 23009-1:2026 (Sixth edition, 2026-07)` | exit 0, salida idéntica |
| `bin/check-context-coherence.py` | exit 0 — `OK: 296 identificadores definidos en 10 archivos; todas las referencias resuelven.` | exit 0, salida idéntica |
| `bin/check-context-vocabulary.py` | exit 0 — `HALLAZGOS=0 TIPOS=0 SIN_RESOLVER=0` | exit 0, salida idéntica |
| `bin/check-context-interfaces.py` | exit 0 — `OK: 75 index rows (I-MPD 27, I-REQ 16, I-RES 32) …; 36 retired ids …` | exit 0, salida idéntica |

"Salida idéntica" es `diff` entre la salida guardada antes y la de después,
vacío. Además, después: `check-behaviour.py` exit 0, `check-scenarios.py` exit
0. `check-dash-conformance.py --source spec-source`: exit 1 con `FAIL 6`,
igual que en un worktree de `HEAD` antes de los cambios (`FAIL 6`; la única
diferencia es `DASH-REF` NOT_VERIFIABLE en el worktree porque no tiene
`.env.agent`). Los 6 FAIL (R12.1a ×3 `missing squeezeback-frame`, R34.1a, …)
son del `spec-source/` actual, no de esta task.

## 6. Guía de signaling de IAB y códigos `pos` de AdCOM

Alcance: `context/ spec-source/ context-analysis/ prompts/` (después de
regenerar el mirror).

```
$ grep -rniI -- 'Signaling-Implementation' <scope>      → exit 1 (nada)
$ grep -rniI -- 'signaling guid' <scope>                → exit 1 (nada)
$ grep -rniI -- 'Signaling Guidance' <scope>            → exit 1 (nada)
$ grep -rniI -- 'AdCOM' <scope>
context-analysis/iab-ad-templates.md:71:  `plcmt` attribute and the AdCOM enumeration (line 56); they are a
$ grep -rniI -- 'OpenRTB' <scope>
context-analysis/iab-ad-templates.md:70:- Digital Video Placement Types are deferred by the source to the OpenRTB
$ grep -rniI -- 'plcmt' <scope>
context-analysis/iab-ad-templates.md:71:  `plcmt` attribute and the AdCOM enumeration (line 56); they are a
$ grep -rniI -- 'placement type' <scope>
context-analysis/iab-ad-templates.md:70:- Digital Video Placement Types are deferred by the source to the OpenRTB
$ grep -rnwI -- 'pos' <scope>                           → exit 1 (nada)
$ grep -rniI -- 'iab.\{0,40\}signal\|signal.\{0,40\}iab' <scope>
context-analysis/iab-ad-templates.md:48: (Squeezeback: "signalled in the bid request")
context-analysis/iab-ad-templates.md:49: (Overlay: "signalled in the bid request")
```

Control positivo: las mismas búsquedas sobre una copia con una línea plantada
(`AdCOM pos 7 per the CTV Ad Portfolio Signaling Guidance
(Signaling-Implementation-Guidelines.md)`) la encuentran las cuatro
(`Signaling-Implementation`, `signaling guid`, `Signaling Guidance`, `-w pos`),
exit 0. (Un primer intento pasó el alcance como una sola palabra en zsh y no
buscó nada; se repitió con el alcance como array.)

**Resultado:** nuestro texto no toca la guía de signaling ni los códigos
`pos`. El único rastro es la nota del mirror que remite los *Placement Types*
a `plcmt` de OpenRTB/AdCOM (v2.0 línea 56), y no genera filas. Nada que migrar.
