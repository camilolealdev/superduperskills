---
name: provider-adapter-normalizer
description: >-
  Traduce un contrato de solicitud neutral a OpenAI-compatible, Anthropic,
  Gemini, DeepSeek, Qwen/DashScope, GLM/Zhipu, Mistral u otros endpoints sin
  perder restricciones, herramientas, formato, caché o privacidad. Úsalo al
  integrar un proveedor o cuando se detecte una diferencia de protocolo.
metadata:
  category: runtime-core
  version: "1.0"
  side_effects: none
---

# Provider Adapter Normalizer

El adaptador traduce protocolos; no decide si una tarea debe ejecutarse ni
afirma equivalencia semántica entre modelos.

## Contrato neutral

Normaliza primero a una estructura con estas secciones:

```yaml
request:
  task: string
  messages: ordered-list
  output_contract: schema-or-text
  tools: declared-tools
  modality: text|vision|audio|mixed
  reasoning_budget: bounded
policy:
  max_input_tokens: integer
  max_output_tokens: integer
  data_residency: required-region
  allow_cache: boolean
  side_effect_class: none|reversible|external|destructive
```

## Procedimiento

1. Carga la capacidad verificada del modelo elegido.
2. Serializa mensajes y herramientas usando el adaptador declarado.
3. Traduce solo los campos soportados; conserva los no soportados como
   `unmapped` y detiene la ejecución si son obligatorios.
4. Traduce caché como intención (`stable_prefix`, `explicit_breakpoint`,
   `ttl`) y deja que el adaptador aplique la sintaxis real.
5. Calcula un presupuesto aproximado y deja el recuento exacto al SDK o
   endpoint antes de cobrar.
6. Valida que las herramientas, el esquema de salida y los adjuntos no hayan
   cambiado durante la traducción.
7. Devuelve la petición normalizada, los campos descartados y los riesgos.

## Reglas de compatibilidad

- No cambies el orden de mensajes.
- No conviertas una herramienta a texto si la tarea depende de ejecutarla.
- No simules JSON estructurado con instrucciones si el contrato exige JSON
  validado.
- No copies contenido sensible a headers, nombres de modelo o etiquetas de
  trazabilidad.
- No envíes `reasoning_content`, metadatos internos o cadenas cifradas a otro
  proveedor sin una regla explícita del adaptador.
- Si la API es OpenAI-compatible, comprueba capacidades reales: compatibilidad
  de ruta no garantiza igualdad de caché, herramientas, visión o razonamiento.

## Salida

```json
{
  "adapter": "provider-adapter",
  "request": {},
  "mapped_fields": [],
  "unmapped_fields": [],
  "warnings": [],
  "executable": true
}
```

`executable` solo puede ser `true` después de validar capacidades y política.

## Implementación local

La implementación stdlib-only está en `scripts/provider_adapter_normalizer.py`.
No realiza llamadas HTTP ni ejecuta herramientas. Expone:

- `normalize_request(contract, capabilities, adapter)`: valida capacidades y
  produce el payload del dialecto elegido.
- `normalize_response(provider, raw, request_id)`: convierte respuestas
  completas a un contrato común.
- `StreamNormalizer`: pliega SSE, JSONL y chunks compatibles a eventos estables.
- `classify_error(...)`: clasifica fallos y determina si son reintentables.
- `make_idempotency_key(...)`: crea claves deterministas sin secretos.

Los adaptadores de red deben añadir autenticación, timeout, backoff y ejecución
de herramientas fuera de este módulo. Una capability `unknown` nunca habilita
una ruta obligatoria; el caller debe registrar la evidencia y decidir si bloquea
o elige otro proveedor.
