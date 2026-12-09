---
name: prefix-cache-optimizer
description: Organiza prompts y contexto para aprovechar cachés de prefijo únicamente cuando el proveedor y el modelo declaran o reportan esa capacidad. Úsalo en tareas repetitivas o con instrucciones y documentos estables; nunca inventa APIs, precios, hits ni descuentos.
---

# Prefix Cache Optimizer

Optimiza la forma del contexto para que una caché de prefijo pueda reutilizar trabajo estable. No es una caché semántica de respuestas y no garantiza ahorro cuando el proveedor no expone esa capacidad.

## Principio

Un prefijo elegible debe ser estable, idéntico según la semántica del proveedor y compatible con el mismo modelo, cuenta, región, política y versión de instrucciones. La información variable va después. La caché no debe alterar el significado del prompt.

## Procedimiento

1. Consulta el registro de capacidades o la documentación disponible para saber si el proveedor/modelo soporta caché de prefijo, qué señales de uso devuelve y qué límites declara. Si no hay datos, marca `unknown`; no supongas que una API compatible tiene la misma semántica.
2. Divide el request en capas:
   - prefijo estable: contrato de sistema, reglas del proyecto, esquema de salida y referencias realmente compartidas;
   - contexto estable de la tarea: documentación y decisiones que se reutilizan en la misma ejecución;
   - sufijo variable: solicitud actual, estado cambiante, fecha, nonce, resultados recientes y argumentos de la llamada.
3. Coloca primero lo estable y evita insertar antes de él timestamps, IDs aleatorios, contadores, logs, resultados de herramientas o texto que cambie en cada turno.
4. Agrupa instrucciones compatibles y elimina duplicados, pero no fusiones reglas con prioridades distintas ni cambies el orden que el proveedor usa para interpretar mensajes.
5. Define una identidad conceptual de caché con: proveedor, modelo, versión de prompt, tenant/ámbito, política de seguridad, huella del prefijo y caducidad declarada. Nunca compartas una entrada entre tenants o políticas incompatibles.
6. Mantén el sufijo pequeño con `context-relevance-pruner`; usa `budget-aware-execution` para decidir si reorganizar aporta más que el coste de preparar la petición.
7. Si el proveedor reporta uso de caché, registra hit/miss, tokens cacheados y ahorro reportado. Si no lo reporta, registra solo `eligible` y `unknown`; no conviertas una reordenación en ahorro medido.

## No inventar APIs

No añadas parámetros, headers, nombres de campos, descuentos, TTL, umbrales ni endpoints específicos en esta skill. Esos datos deben venir de la documentación oficial o de la configuración del adaptador del proveedor. Si la capacidad no está confirmada, el comportamiento seguro es enviar un prompt normal.

## Validaciones

- Comparar el prompt antes y después en significado: mismas restricciones, herramientas autorizadas, esquema, ejemplos y criterios de éxito.
- Verificar que la huella excluye secretos, datos personales innecesarios y valores variables.
- Confirmar que el modelo y la versión de instrucciones son los mismos; un cambio invalida la elegibilidad.
- Comprobar que los límites de contexto siguen siendo válidos y que el sufijo no desplaza el contrato fuera de la ventana.
- Medir solo con señales del proveedor o una métrica local claramente etiquetada como estimación.

## Límites

- No fuerces caché para información sensible, altamente cambiante o con política de residencia incompatible.
- No sacrifiques legibilidad, seguridad o prioridad de instrucciones para ganar longitud de prefijo.
- No asumas que un hit de prefijo produce la misma calidad, latencia o precio en todos los proveedores.
- Si el proveedor rechaza la estructura o cambia la semántica, elimina la optimización y continúa sin caché.

## Diferencia con semantic-cache-policy

Esta skill optimiza la reutilización de un prefijo de entrada durante una ejecución compatible. `semantic-cache-policy` decide si una respuesta previa puede reutilizarse para una solicitud parecida. Pueden combinarse, pero tienen claves, riesgos e invalidaciones diferentes.

## Salida

Produce una decisión: `eligible`, `not-eligible` o `unknown`, las capas estable/variable, la huella conceptual sin secretos, la razón, los requisitos del proveedor y las métricas realmente disponibles. No afirmes ahorro si no existe evidencia.
