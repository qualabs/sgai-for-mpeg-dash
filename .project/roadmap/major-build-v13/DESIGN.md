---
description: "El build mayor v13: reconstruir la spec desde context/ con todo lo acumulado desde v12.6 (fase 07 y document-first), y decidir los carriers que el incremental no pudo ubicar."
status: idea
category: chore
depends_on: [document-first, conformance-tests, code-first-pipeline, reference-player, reference-player-fixes]
origin: "el líder del proyecto, 2026-10-27, al cerrar la fase 07 sin rebuild"
---

El incremental sobre v12.6 (anchor `924afcb`) terminó en `RESULT: MAJOR
RECOMMENDED`: 82 secciones cambiadas, 36.9% de la base (tope 30%), y 19
cambios de clase `needs-structure`. La lista de lo que necesita el mayor es la
tabla `## Not placed` de `output-analysis/v12.7-context-delta.md`: sobre todo
los carriers de R41 (audio), R42 (beacons de ocurrencia, del que cuelgan R1.6,
R5.9 y R47), R44, R48 y R23.2. Los beacons de slot de R13.7 ya no esperan
carrier: R13.7 se retiró en la fase 12 (ADR 0090).

El líder del proyecto: se hace al final, juntando la fase 07 con document-first y multiview, en vez de un mayor por cada
una. El perfil multi-asset no entra: quedó en el backlog (2026-10-27).

Después, el mismo 2026-10-27, multiview también salió del v13 y quedó en backlog (LOG.md).

Se invoca como dice el `CLAUDE.md` del proyecto (`build-all.prompt`, con
`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`, en background).

## Texto decidido para el build (fase 12, N-12, ADR 0099)

`spec-source/` no se tocó en la fase 12; el v13 escribe esto tal cual.

- **§3.1, "Slot timeline", la parte de pausa** pasa a: *"For a pause slot
  it is the timeline of the pause ad itself, which advances while the pause
  ad is on screen even though the primary content's presentation time is
  frozen (§4.5.10). A pause ad with no media timeline of its own (an image,
  an HTML document) gets one from the Player: it starts at zero when the ad
  is first rendered and advances at the rate of the wall clock while the ad
  stays on screen. For a linear or an overlay slot it advances at the
  playback speed of the primary content (§4.5.12); a pause slot advances at
  normal speed, since the primary content is paused."*
- **PLY-65** suma, para `repeat`, lo mismo que R32.1: *"each pass is a new
  presentation of each candidate, and its beacons fire again"*.

## Lo que recibe de la fase 12 (`reference-player-fixes`, cerrada 2026-11-28)

- `context/` ya trae las decisiones N-1 a N-12 (ADR 0088–0099): criterios nuevos R1.7, R1.8, R1.9, R4.12, R6.8, R13.9, R16.3, R36.8; cambiados R4.5, R6.5, R12.4, R12.5, R13.1, R13.3, R13.8, R16 (intro), R32.1, R34.6, R36.1, R40.9; R13.7 retirado; UC-07 sólo legacy, UC-23 nuevo, variante `repeat` de UC-05. El v13 los absorbe con el resto de los 126+ commits de `context/` desde `924afcb`.
- Lo que la spec v12.6 dice distinto y el build tiene que reescribir: PLY-49 (retomar, ADR 0025), §5.1.3 (MUST desde el primer candidato, ADR 0028), R-PUB-5 (`@executeOnce` también en overlay), PLY-26/PLY-37/R-PLY-13 (R4.5 defensiva), PLY-80 (despacho de DASH), Annex H.3 (precarga), Annex G.9 (remite a UC-17), el anexo nuevo de R13.9, y §3.1 / PLY-65 con el texto de la sección de arriba.
- La fila de H.7 (src:4267) dice "5:25 / 65 s" donde H.4-1 da 5:15 / 55 s.
- Después del v13: los tests de las mitades que hoy no tienen carrier en `spec-source/` (Y-1 a Y-3: `squeezeback-frame`, tracking por opción, `@executeOnce`/`@startWithOffset` en overlay) y los 6 FAIL de `--source spec-source` que les corresponden.
