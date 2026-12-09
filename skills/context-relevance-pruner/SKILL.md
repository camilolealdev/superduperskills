---
name: context-relevance-pruner
description: Reduce el contexto de una tarea conservando intención, restricciones, dependencias y evidencia necesarias para completar y validar el resultado. Úsalo antes de una llamada costosa o cuando el contexto crezca; no sustituye la compresión general de tokensaver/context-mode.
---

# Context Relevance Pruner

Poda por utilidad para la tarea actual. El objetivo es disminuir tokens sin provocar relecturas, pérdida de requisitos ni respuestas plausibles pero incorrectas.

## Frontera con skills existentes

- `token-savings` selecciona el conjunto de skills antes de trabajar.
- `token-efficiency` evita leer dos veces lo mismo y favorece llamadas agrupadas.
- `tokensaver` y `context-mode` resumen o limpian historiales largos.
- Esta skill actúa sobre los elementos que se van a enviar o retener para una fase concreta: mensajes, resultados de herramientas, documentos, fragmentos RAG, decisiones y artefactos.
- `agent-observability` puede registrar qué se conservó y qué se descartó; no guardes el contexto completo por defecto.

## Modelo de elementos

Representa cada pieza con una ficha interna, aunque no la muestres al usuario:

```yaml
id: estable-en-la-ejecucion
kind: user_intent | constraint | evidence | decision | artifact | error | tool_result | background
source: ruta, mensaje o herramienta
relevance: required | useful | uncertain | irrelevant
dependency_of: []
freshness: current | stale | unknown
sensitivity: public | private | secret
size_tokens: unknown
provenance: cómo verificarlo
```

## Procedimiento

1. Extrae un contrato de preservación: objetivo del usuario, formato de salida, restricciones, nombres y rutas exactas, números, fechas, errores, decisiones aprobadas, criterios de aceptación y evidencia requerida.
2. Separa el contexto en cuatro grupos: imprescindible, útil para la fase actual, incierto y prescindible. Ante duda entre útil e incierto, conserva o verifica; no adivines.
3. Elimina duplicados exactos y resultados superseded solo si existe una versión más reciente y equivalente. Conserva el origen y el motivo de sustitución.
4. Para texto largo, conserva primero encabezados, definiciones, restricciones, tablas de datos, fragmentos que soportan afirmaciones y bloques alrededor de errores. No conserves una introducción si no afecta la decisión.
5. Para código o archivos, conserva rutas, firmas, imports relevantes, configuración, errores y el rango mínimo que mantiene dependencias. No reemplaces un archivo por un resumen si la siguiente acción necesita editarlo.
6. Para resultados de herramientas, conserva tipo, estado, identificadores, campos solicitados, errores y una proyección acotada. Si el dato puede cambiar el resultado, conserva el valor exacto y su fuente.
7. Comprime solamente cuando puedas reconstruir el significado operativo. Un resumen debe incluir hechos, decisiones, incertidumbres, números, referencias y acciones pendientes; no mezcles hechos con inferencias.
8. Recalcula la poda cuando cambien el objetivo, el modelo, la fase, la evidencia requerida o el estado del trabajo. No reutilices una poda de una tarea diferente.

## Validación antes de descartar

Comprueba que el contexto reducido todavía permite responder:

- ¿Cuál es la solicitud exacta y qué está prohibido o autorizado?
- ¿Qué archivos, entidades, cifras, fechas y nombres no pueden cambiar?
- ¿Qué evidencia o prueba debe producirse?
- ¿Qué dependencia impediría continuar si se elimina?
- ¿Podría el elemento causar una decisión de seguridad, privacidad o side effect?

Si una respuesta es “no sé”, conserva el elemento o busca una versión acotada. Después de podar, compara los requisitos y datos críticos con el contexto original mediante un checklist o una prueba equivalente.

## Límites

- No elimines consentimiento, políticas, advertencias de seguridad, instrucciones del usuario, evidencia requerida ni condiciones de parada para ahorrar tokens.
- No envíes secretos a un resumen, caché o modelo remoto. La sensibilidad desconocida se trata como privada hasta clasificarla.
- No uses similitud semántica como prueba de equivalencia para números, código, contratos, nombres propios o requisitos legales.
- No comprimas agresivamente solo por superar un porcentaje fijo del contexto; usa el riesgo y la utilidad de la fase.
- Si la poda puede cambiar la respuesta, declara la incertidumbre o solicita una decisión; no presentes el resultado como exacto.

## Salida

Entrega un contexto de fase con: contrato preservado, elementos retenidos, elementos resumidos, elementos descartados, motivos, referencias de origen, incertidumbres y comprobación de preservación. Registra solo metadatos acotados en observabilidad: conteos, tamaños, hashes o categorías, no el contenido sensible completo.
