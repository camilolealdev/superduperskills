---
name: semantic-cache-policy
description: Decide de forma segura cuándo reutilizar una respuesta previa semánticamente similar y cuándo invalidarla, revalidarla o ejecutar de nuevo. Úsalo para tareas repetitivas, consultas de lectura o resultados costosos; no cachea side effects ni sustituye la validación de evidencia.
---

# Semantic Cache Policy

Una coincidencia semántica no prueba que dos tareas sean equivalentes. La política debe priorizar corrección, frescura, privacidad y alcance antes que el ahorro.

## Qué diferencia de otras skills

- `prefix-cache-optimizer` reorganiza una entrada estable para una caché del proveedor.
- Esta skill decide si una salida anterior responde a una solicitud actual.
- `tokensaver` y `context-mode` reducen contexto de la sesión, no autorizan reutilizar respuestas.
- `agent-observability` registra hits, misses e invalidaciones con datos redacted; no almacena por defecto el prompt completo.

## Identidad de una entrada

Una entrada reutilizable debe asociarse, como mínimo, con una huella de:

```yaml
request_intent: intención normalizada sin borrar restricciones
task_contract: formato, criterios y políticas de salida
relevant_context: huellas de documentos, archivos, estado o versión
model_policy: modelo, configuración relevante y herramientas permitidas
environment: tenant, usuario, permisos, región y dependencia externa
freshness: timestamp, TTL o versión de origen si existe
provenance: fuentes y validaciones que produjeron la respuesta
```

No guardes secretos ni datos personales en una clave. La entrada debe usar referencias, hashes o redacción según la política de privacidad.

## Decisión de elegibilidad

Permite reutilización solo si todas estas condiciones pasan:

1. La intención actual coincide y no se perdió ninguna restricción explícita.
2. El formato, idioma, nivel de detalle y criterios de aceptación son compatibles.
3. Los documentos, datos, permisos, herramientas y estado externo siguen siendo válidos.
4. La respuesta es de lectura o derivación; no ejecuta ni confirma una acción externa.
5. La frescura y el alcance cumplen la política configurada.
6. El nivel de evidencia requerido permite reutilización o la entrada puede revalidarse.
7. El usuario, tenant, región y política de datos coinciden.

Si falta una señal crítica, devuelve `unknown` y ejecuta de nuevo. No conviertas una similitud alta en autorización implícita.

## Flujo

1. Normaliza la solicitud preservando negaciones, cifras, fechas, nombres, alcance y restricciones.
2. Busca candidatos dentro del mismo ámbito y aplica filtros exactos de seguridad, versión, frescura y contrato antes de cualquier similitud semántica.
3. Compara el candidato con la tarea actual. La similitud es una señal de recuperación, no el criterio final.
4. En un hit potencial, valida esquema, citas/evidencia, datos cambiantes y condiciones de parada. Repara o regenera si solo una parte es reutilizable.
5. En un miss o candidato dudoso, ejecuta la tarea y guarda únicamente lo necesario junto con su procedencia y política de invalidación.
6. Invalida por cambio de archivo, documento, permiso, modelo/prompt, herramienta, versión, usuario/tenant, región, TTL, evidencia o política. Si el origen es desconocido, no reutilices.

## Prohibiciones y límites

- No cachees respuestas que impliquen borrar, publicar, comprar, enviar mensajes, cambiar permisos o modificar producción.
- No reutilices sin revalidación en medicina, legal, finanzas, seguridad, identidad o cualquier dominio de alto impacto.
- No uses una entrada de otro usuario, proyecto, tenant o región aunque el texto parezca igual.
- No caches respuestas con secretos, credenciales o PII sin una política explícita de protección y retención.
- No afirmes `cache_hit`, ahorro o equivalencia si el almacenamiento no lo reporta o no hay una huella verificable.
- No hagas bucles de revalidación: define un máximo y, si falla, ejecuta de nuevo o informa la incertidumbre.

## Salida

Devuelve internamente `hit`, `miss`, `unknown`, `revalidate` o `ineligible`, con razón, ámbito, frescura, validaciones realizadas, fuente y decisión de almacenamiento. Observabilidad puede medir hit rate, invalidaciones, regeneraciones, tokens evitados y errores posteriores, siempre con redacción.
