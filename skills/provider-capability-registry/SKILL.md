---
name: provider-capability-registry
description: >-
  Mantén y consulta una matriz verificable de proveedores y modelos de IA,
  incluyendo contexto, herramientas, JSON estructurado, visión, caché,
  idiomas, residencia, límites, coste y latencia. Úsalo antes de enrutar una
  tarea multi-modelo o cuando una API cambie; no infiere capacidades ausentes.
metadata:
  category: runtime-core
  version: "1.0"
  side_effects: none
---

# Provider Capability Registry

Construye la fuente de verdad que permite que el runtime sea compatible con
proveedores estadounidenses, chinos, europeos y locales sin convertir el país
del proveedor en una regla de decisión.

## Entrada mínima

- `config/providers.yaml` o un registro equivalente.
- Identificador de proveedor, adaptador, modelo y endpoint.
- Fuente verificable y fecha de comprobación para capacidades que cambian.
- Política de residencia y referencia externa a las credenciales.

Nunca aceptes una clave, token, contraseña o valor secreto dentro del registro.

## Contrato de capacidad

Cada modelo debe declarar, como mínimo:

```yaml
id: provider-model
adapter: openai-compatible
enabled: true
auth:
  mode: api_key_ref
  api_key_env: PROVIDER_API_KEY
capabilities:
  text_input: true
  text_output: true
  context_tokens: 128000
  structured_output: unknown
  tool_calling: unknown
  vision: false
  streaming: true
  prompt_cache: explicit
  languages: [es, en]
  reasoning_class: medium
  residency: declared-region
limits:
  max_output_tokens: unknown
economics:
  input_cost_unit: unknown
  output_cost_unit: unknown
  as_of: unknown
  source: unknown
```

Usa `unknown` cuando no exista evidencia. `unknown` no significa `true` y no
puede satisfacer una capacidad obligatoria.

## Procedimiento

1. Lee la política global y el perfil activo.
2. Valida forma, tipos, nombres, URLs y ausencia de secretos.
3. Normaliza nombres de capacidades a este vocabulario: `vision`,
   `audio_input_or_output`, `structured_output`, `tool_calling`, `streaming`,
   `prompt_cache`, `context_cache`, `reasoning`, `batch` y `local`.
4. Registra fuente, fecha, versión del modelo y alcance de la prueba.
5. Separa capacidad documentada, capacidad observada y capacidad inferida.
6. Rechaza entradas que contradigan la política de residencia o que intenten
   habilitar un modelo desactivado.
7. Devuelve candidatos y las capacidades faltantes para cada candidato.

## Salida

Entrega un informe estructurado con `provider`, `model`, `capabilities`,
`verified_at`, `source`, `unknowns`, `policy_conflicts` y `route_eligible`.
Incluye una razón legible para cada exclusión. No presentes el modelo como
compatible solo porque tenga una API parecida.

## Límites y parada

- Si faltan contexto, residencia, autenticación externa o una capacidad
  requerida, detente o selecciona otro candidato.
- No enrutes por popularidad, país o precio únicamente.
- No actualices precios o modelos sin fecha y fuente.
- No conviertas errores de endpoint en una nueva capacidad.
- Si la información está obsoleta, marca el registro como `stale` y exige
  comprobación antes de producción.
