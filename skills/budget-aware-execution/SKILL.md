---
name: budget-aware-execution
description: Planifica y adapta el presupuesto total de tokens, coste, latencia, llamadas a herramientas y reintentos para completar una tarea correctamente. Úsalo en tareas multi-paso, contextos grandes o cuando el usuario pida ahorrar tokens; no reemplaza la selección de skills de token-savings ni la disciplina general de token-efficiency.
---

# Budget-Aware Execution

Optimiza el coste total hasta completar la tarea, no el coste de una llamada aislada. Una respuesta barata que obliga a releer archivos, corregir errores o repetir herramientas no es una optimización.

## Cuándo activarlo

Actívalo cuando exista al menos una de estas señales:

- la tarea tiene varias fases, herramientas, archivos o entregables;
- el contexto es grande, el límite del modelo es incierto o ya hubo compresión;
- hay una restricción de coste, latencia, tokens o número de llamadas;
- hay que decidir entre ejecución rápida, equilibrada, privada o de máxima calidad;
- una reparación o escalamiento puede ser más caro que planificar antes.

Para una pregunta simple de una sola respuesta, aplica solo una versión mínima: fija el criterio de finalización y evita trabajo especulativo.

## Contrato de entrada

Construye un plan de presupuesto con estos campos. Si un dato no está disponible, márcalo como `unknown`; no inventes precios, ventanas de contexto ni capacidades del proveedor.

```yaml
task:
  objective: "resultado verificable"
  acceptance_checks: []
constraints:
  max_total_tokens: unknown
  max_cost: unknown
  max_latency: unknown
  max_tool_calls: unknown
risk: low | medium | high | critical
quality_floor: minimum | solid | high | evidence_required
current_usage:
  input_tokens: unknown
  output_tokens: unknown
  tool_calls: 0
  retries: 0
```

## Procedimiento

1. Define el entregable mínimo que satisface la solicitud y sus comprobaciones obligatorias. No asignes presupuesto a trabajo que no cambia ese resultado.
2. Divide el presupuesto total en fases: descubrimiento, ejecución, herramientas, validación, reparación y entrega. La proporción es configurable; reserva siempre capacidad para validar y recuperarte de un fallo.
3. Carga primero el paquete mínimo de skills. `token-savings` decide qué skills son pertinentes; esta skill decide cuánto trabajo puede hacer el paquete elegido.
4. Antes de cada fase, estima el valor esperado: `ganancia_de_calidad / coste_incremental`. Continúa si mejora el resultado o reduce riesgo; detente si solo añade explicación o exploración.
5. Recalcula después de cada llamada importante usando señales observadas: tokens reportados, tamaño real del resultado, tiempo, errores, reintentos y progreso hacia el contrato.
6. Si el presupuesto se reduce, recorta primero exploración redundante, formato ornamental y consultas de baja utilidad. Conserva restricciones del usuario, evidencia, seguridad, aprobaciones, pruebas y rutas de archivos.
7. Escala a un modelo, skill o fase más costosa solo si queda evidencia de que el nivel actual no puede alcanzar el `quality_floor`. Registra la razón y el presupuesto restante.
8. Termina en cuanto el contrato esté satisfecho y validado. No uses el presupuesto restante para inventar mejoras no solicitadas.

## Límites y fallos

- No conviertas un límite de tokens en permiso para omitir validaciones de seguridad, consentimiento, privacidad o side effects.
- No establezcas un número universal de tokens por modelo. Los límites son datos de configuración o señales del proveedor.
- No hagas reintentos ilimitados. Cada reintento debe tener una causa distinta, una corrección concreta y un máximo configurable.
- Si el presupuesto es insuficiente, entrega el estado parcial verificable, lo que falta y la decisión que necesita el usuario; no afirmes que terminaste.
- Si el uso real no está disponible, usa estimaciones etiquetadas como estimaciones y evita presentar ahorros como medidos.

## Coordinación

- `token-efficiency` evita relecturas, verbosidad y llamadas redundantes durante la ejecución.
- `tokensaver` y `context-mode` gestionan compresión y limpieza de sesiones largas; no vuelvas a resumir el historial solo por usar esta skill.
- `context-relevance-pruner` decide qué contexto conservar cuando el presupuesto exige reducir entradas.
- `tool-call-minimizer` controla la cantidad y secuencia de herramientas.
- `agent-observability` registra métricas. Esta skill produce decisiones y campos de presupuesto, no un backend de telemetría.

## Salida mínima

Antes de ejecutar, produce internamente un plan con: criterio de finalización, fases permitidas, presupuesto por fase, reserva de recuperación, límites de herramientas, condición de escalamiento y condiciones de parada. Al finalizar, conserva: tokens/coste observados si existen, llamadas, reintentos, validaciones, ahorro estimado o medido y cualquier degradación aceptada.
