---
name: local-model-fallback
description: >-
  Configura un fallback local para Ollama, vLLM, llama.cpp, LM Studio u otros
  endpoints locales cuando privacidad, coste, conectividad o residencia lo
  exijan. Úsalo solo después de verificar capacidades y calidad; local no
  implica automáticamente equivalente al modelo remoto.
metadata:
  category: runtime-core
  version: "1.0"
  side_effects: none
---

# Local Model Fallback

La ruta local es una frontera de privacidad y disponibilidad, no una promesa
de calidad. Debe declarar hardware, modelo, cuantización, contexto y límites.

## Preflight

Comprueba sin enviar datos externos:

- endpoint local accesible y autenticación local si existe;
- modelo instalado, versión, cuantización y ventana de contexto;
- soporte real de streaming, herramientas, JSON, visión y razonamiento;
- memoria/VRAM disponible y concurrencia segura;
- idioma y calidad mínima de la tarea;
- almacenamiento y logs sin secretos.

## Procedimiento

1. Clasifica los datos y confirma que la política permite la ruta local.
2. Prueba el endpoint con una solicitud sintética, nunca con datos del usuario.
3. Compara la respuesta con el contrato de salida y la suite dorada.
4. Calcula latencia p95, tokens, errores y consumo aproximado.
5. Activa como primaria o fallback solo si las capacidades y compuertas pasan.
6. Si la tarea requiere una capacidad ausente, devuelve `blocked` o escala a
   un proveedor aprobado; no elimines requisitos para que la ruta pase.

## Seguridad

- No expongas `localhost` a la red sin autorización y controles explícitos.
- No copies secretos en prompts, logs, modelos descargados o nombres de jobs.
- No cambies de local a remoto sin revisar residencia y consentimiento de la
  política activa.
- Mantén el límite de herramientas y aprobación para efectos externos.

## Salida

Entrega `endpoint`, `model`, `capabilities_verified`, `privacy_boundary`,
`quality_baseline`, `resource_limits`, `fallback_eligible` y `gaps`.
