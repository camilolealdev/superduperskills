---
name: provider-health-monitor
description: >-
  Monitorea salud operativa de proveedores y modelos: errores, latencia,
  rate limits, disponibilidad, caché, cambios de endpoint, precio y
  deprecaciones. Úsalo para alimentar routing y fallback; no modifica claves
  ni cambia producción sin autorización.
metadata:
  category: runtime-core
  version: "1.0"
  side_effects: none
---

# Provider Health Monitor

Convierte señales operativas en datos de routing con fecha, ventana y fuente.
No confunde una respuesta exitosa con una respuesta correcta.

## Métricas mínimas

- disponibilidad y errores por proveedor/modelo;
- p50/p95 de latencia y tiempo en cola;
- rate limits, reintentos y circuit-breaker state;
- tokens de entrada, salida y caché;
- coste observado frente al configurado;
- tasa de validación de esquema, evidencia y tarea;
- cambios de modelo, endpoint, límites o política;
- salud del adaptador y compatibilidad de herramientas.

## Procedimiento

1. Define una ventana y un volumen mínimo antes de sacar conclusiones.
2. Redacta prompts, argumentos de herramientas, secretos y datos personales.
3. Agrega señales por modelo y proveedor; no mezcles clases incompatibles.
4. Compara contra baseline y marca muestras pequeñas como baja confianza.
5. Cambia el estado a `healthy`, `degraded`, `unavailable` o `unknown`.
6. Expón la señal al router con TTL; una alerta obsoleta no bloquea para
   siempre una ruta.

## Umbrales recomendados

Configura los valores por perfil. Un ejemplo razonable es abrir circuit breaker
tras varios errores consecutivos o p95 fuera del SLO durante una ventana; nunca
uses un número universal sin observar tráfico y proveedor.

## Salida

Entrega `health`, `window`, `sample_size`, `confidence`, `signals`,
`recommended_action`, `last_verified` y `privacy_redaction_status`.

`recommended_action` puede ser `keep`, `deprioritize`, `probe`, `fallback` o
`block`. Toda acción mutante requiere una política explícita y rollback.
