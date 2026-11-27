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
