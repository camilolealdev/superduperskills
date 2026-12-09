---
name: model-policy-router
description: >-
  Selecciona proveedor y modelo según contrato de tarea, capacidad verificada,
  presupuesto, latencia, calidad, idioma, privacidad y residencia. Úsalo al
  iniciar una tarea multi-modelo o al comparar rutas; no enruta por país,
  popularidad o precio aislado.
metadata:
  category: runtime-core
  version: "1.0"
  side_effects: none
---

# Model Policy Router

La decisión debe ser explicable y determinista antes de usar un clasificador
LLM. La política del usuario siempre domina la optimización de coste.

## Señales obligatorias

- Tipo de tarea: lectura, generación, código, visión, audio, herramienta,
  decisión sensible o efecto externo.
- Calidad mínima y formato de salida.
- Presupuesto de tokens, dinero y latencia.
- Capacidades necesarias y capacidades que son opcionales.
- Idioma y preservación de nombres, cifras y fechas.
- Clasificación de datos y residencia permitida.
- Estado de salud y tasa de error reciente del proveedor.

## Procedimiento de enrutamiento

1. Rechaza candidatos que violen privacidad, residencia, autorización o
   capacidades obligatorias.
2. Ordena los restantes por `quality_fit`, `capability_fit`, `reliability`,
   `latency_fit`, `cost_fit` y `cache_fit` según el perfil.
3. Si hay empate, conserva una ruta primaria y una alternativa explícita.
4. Explica por qué se excluyeron candidatos.
5. Devuelve la ruta con presupuesto, condiciones de fallback y compuertas.

Ejemplo de puntuación configurable:

```text
score = quality_fit * 0.35
      + capability_fit * 0.25
      + reliability * 0.20
      + latency_fit * 0.10
      + cost_fit * 0.10
```

La fórmula no puede compensar una violación de política: las restricciones
duras se aplican antes de puntuar.

## Escalamiento

- Tarea simple y validable: empieza con la ruta económica.
- Tarea compleja, ambigua o de alto impacto: empieza con la ruta de calidad.
- Falla de esquema, evidencia o herramienta: reintenta una vez con la misma
  ruta si es idempotente; luego escala por capacidad, no por intuición.
- Datos sensibles: elige local o residencia aprobada; no hagas fallback
  transfronterizo silencioso.

## Salida

Produce `primary`, `fallbacks`, `excluded`, `policy_snapshot`, `reason` y
`escalation_conditions`. Si no hay ruta segura, devuelve `blocked` con la
capacidad o autorización faltante.
