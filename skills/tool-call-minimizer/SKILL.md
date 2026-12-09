---
name: tool-call-minimizer
description: Planifica el mínimo conjunto de llamadas a herramientas necesario para completar y verificar una tarea, agrupando operaciones independientes y evitando exploración especulativa. Úsalo en flujos multi-paso; conserva siempre permisos, aprobaciones, seguridad y evidencia obligatoria.
---

# Tool Call Minimizer

Reduce llamadas redundantes y resultados voluminosos sin convertir la eficiencia en una excusa para saltarse una comprobación necesaria. La métrica es el coste total hasta un resultado correcto y verificable.

## Frontera con otras skills

- `token-efficiency` aporta la disciplina general de no releer, leer de forma quirúrgica y agrupar llamadas independientes.
- Esta skill convierte esa disciplina en un plan explícito por tarea: qué herramienta, con qué alcance, en qué orden y con qué condición de parada.
- `agentshield` y las políticas de permisos deciden si una acción está autorizada; esta skill no concede permisos.
- `agent-observability` registra llamadas, latencia, errores, reintentos y resultado; no reemplaza el plan.
- `budget-aware-execution` asigna el presupuesto total y decide cuándo detener o escalar.

## Contrato de planificación

Antes de llamar una herramienta, identifica:

```yaml
goal: qué hecho o artefacto falta
tool: capacidad necesaria, no una herramienta por costumbre
scope: archivos, filas, URLs, campos o recursos mínimos
depends_on: llamadas que deben ocurrir antes
parallel_group: llamadas independientes que pueden agruparse con seguridad
expected_output: proyección mínima útil
stop_when: condición verificable de suficiencia
side_effect: none | reversible | external | destructive
```

## Procedimiento

1. Comprueba si la respuesta ya está en el contexto validado. Si sí, no llames otra vez.
2. Traduce el contrato de la tarea a huecos de información. Elige solo herramientas que llenen un hueco o produzcan el artefacto solicitado.
3. Prefiere la fuente más directa y estable. No navegues, busques o inspecciones “por si acaso”.
4. Reduce el alcance: rutas concretas, campos necesarios, límites de filas, ventanas de tiempo y formato acotado. Si la herramienta no admite proyección, poda su resultado con `context-relevance-pruner` después de recibirlo.
5. Agrupa llamadas independientes en una sola fase cuando no compartan estado mutable, no dependan de la salida de otra y no eleven el riesgo. Mantén secuenciales las acciones con dependencia o side effect.
6. Deduplica por intención y argumentos normalizados. No dedupes una operación externa solo porque parece repetida: exige idempotencia o autorización explícita.
7. Tras cada fase, compara el resultado con el criterio de finalización. Detente cuando haya evidencia suficiente; no recolectes contexto adicional para mejorar una respuesta ya correcta.
8. Si una llamada falla, reintenta solo con una causa y corrección concreta. Cambia de fuente o pide aclaración si el mismo fallo persiste; no repitas en bucle.

## Presupuesto y seguridad

- Define un máximo configurable de llamadas totales, por herramienta, reintentos y tiempo. Si no existe, usa una política conservadora y registra que fue implícita.
- Las llamadas de aprobación, seguridad, verificación o auditoría no se omiten por ahorrar tokens.
- Nunca paralelices acciones con efectos externos si el orden importa, si hay riesgo de duplicación o si no hay idempotencia conocida.
- No envíes credenciales, PII o contexto privado a una herramienta que no esté autorizada para recibirlo.
- Si el resultado de una herramienta puede cambiar una decisión de alto impacto, conserva la fuente y el valor exacto, no solo un resumen.

## Validación

Antes de terminar, confirma: herramientas usadas y motivo, llamadas evitadas por reutilización, llamadas agrupadas, errores/reintentos, evidencia obtenida, side effects realizados y condición de parada. Si faltó una llamada necesaria, dilo; no presentes una inferencia como resultado observado.

## Relación con caché y contexto

Consulta `semantic-cache-policy` antes de repetir una consulta costosa y `prefix-cache-optimizer` cuando muchas llamadas comparten instrucciones estables. No confundas una respuesta cacheada con una verificación actual. Usa `context-relevance-pruner` para limitar entradas y salidas, y `budget-aware-execution` para decidir si otra llamada justifica su coste.

## Salida

Produce un plan compacto de llamadas y, al finalizar, un recibo de ejecución con: llamadas realizadas, agrupaciones, deduplicaciones, resultados suficientes, fallos, reintentos, side effects y métricas disponibles. El recibo debe poder ser consumido por `agent-observability` sin persistir datos sensibles innecesarios.
