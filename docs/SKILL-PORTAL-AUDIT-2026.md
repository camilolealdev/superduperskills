# Auditoría de portales de skills — 2026-12-05

## Decisión

Se revisaron señales públicas de GitHub, el ecosistema skills.sh/Skills CLI, repositorios oficiales de Anthropic, directorios curados de Agent Skills y lanzamientos de Product Hunt. Se incorporaron **15 skills locales originales**: tres por categoría en cinco categorías. No se copiaron instrucciones de terceros ni se ejecutaron paquetes externos.

La selección prioriza huecos que el vault tenía parcialmente cubiertos: evaluación de agentes, observabilidad, seguridad de skills/MCP, pruebas combinatorias y de contrato, preparación de release, forensia de repositorios y disciplina de lanzamiento/marketplace.

## Portales y señales revisados

| Portal / fuente | Señal útil | Decisión |
|---|---|---|
| [vercel-labs/skills](https://github.com/vercel-labs/skills) y [skills.sh](https://skills.sh/) | Descubrimiento e instalación multi-agente; búsqueda por skill y compatibilidad con muchos agentes | Mantener `skills-cli`; usar el portal como radar, no como certificación |
| [anthropics/skills](https://github.com/anthropics/skills) | Skills autocontenidas con `SKILL.md`, recursos progresivos y workflows de testing/MCP | Adoptar el formato y la disciplina de alcance; no vendorizar contenido sin revisar licencia |
| [seb1n/awesome-ai-agent-skills](https://github.com/seb1n/awesome-ai-agent-skills) | Cobertura explícita de evaluación de agentes y workflows reproducibles | Crear `agent-evaluation` |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | Catálogo cross-agent con testing, APIs, observabilidad y herramientas de ingeniería | Alimentar el radar de testing/operación; no tratar estrellas como prueba de calidad |
| [garymike/skills](https://github.com/garymike/skills) | Revisión separada de la superficie de ejecución del agente y la del desarrollador | Crear `skill-security-review` |
| [basitalisandhu/agent-security-skills](https://github.com/basitalisandhu/agent-security-skills) | Threat modeling, auditorías de configuración, revisión MCP, prompt injection y session review | Crear `mcp-security-review` y `agent-incident-review`; sumar `agent-threat-model` fuera del core |
| [thirtysix/awesome-agent-skills](https://github.com/thirtysix/awesome-agent-skills) | Enfoque security-first, forensia, observabilidad y validación antes de ejecutar | Crear `agent-observability`, `repo-forensics` y `dependency-risk-audit` |
| [omkamal/pypict-skill](https://github.com/omkamal/pypict-skill) | Generación pairwise para reducir matrices de combinaciones sin perder interacciones | Crear `pairwise-test-generation` |
| [testmu-ai/api-skill](https://github.com/testmu-ai/api-skill) | Skills para diseñar, asegurar y probar APIs | Crear `api-contract-fuzzing` |
| [khasky/awesome-agent-skills](https://github.com/khasky/awesome-agent-skills) | Auditoría de claims públicos contra implementación y evidencia | Crear `claims-audit` |
| [skillmds/skillmd](https://github.com/skillmds/skillmd) | Lint, búsqueda, instalación y escaneo de skills con procedencia visible | Crear `marketplace-readiness`; mantener `skill-inspector` como gate previo |
| [Product Hunt — AI Skills Manager](https://www.producthunt.com/products/ai-skills-manager) | Demanda por descubrir, instalar, activar y compartir skills cross-agent | Crear `marketplace-readiness` y reforzar claims/licencia/rollback |
| [Product Hunt — AI agents](https://www.producthunt.com/categories/ai-agents) | Lanzamientos recientes centrados en equipos, automatización, memoria, observabilidad y coordinación | Crear `launch-experiment` y `competitor-signal-audit` |

## 15 incorporaciones

| Categoría | Skill | Propósito | Core |
|---|---|---|---:|
| AI_AGENTS | `agent-evaluation` | Evaluaciones reproducibles de calidad, seguridad, coste y regresión | Sí |
| AI_AGENTS | `agent-observability` | Trazas, métricas, coste, latencia, redacción y replay | Sí |
| AI_AGENTS | `agent-incident-review` | Investigación causal y postmortems de incidentes agénticos | No |
| SECURITY_OWASP | `skill-security-review` | Auditoría de SKILL.md, scripts, permisos y supply chain | Sí |
| SECURITY_OWASP | `mcp-security-review` | Auditoría de servidores, herramientas y fronteras MCP | Sí |
| SECURITY_OWASP | `agent-threat-model` | Modelado de amenazas para agentes, skills y herramientas | No |
| TESTING_QA | `pairwise-test-generation` | Matrices combinatorias compactas con restricciones | No |
| TESTING_QA | `api-contract-fuzzing` | Fuzzing de APIs guiado por contrato y autorización | No |
| TESTING_QA | `release-readiness` | Gate de release con tests, seguridad, rollback y operación | Sí |
| ENGINEERING_PRACTICES | `repo-forensics` | Forensia read-only de estructura, historia y drift | No |
| ENGINEERING_PRACTICES | `claims-audit` | Claims públicos contrastados con código y evidencia | No |
| ENGINEERING_PRACTICES | `dependency-risk-audit` | Riesgo de dependencias, plugins, MCP y lockfiles | No |
| MARKETING_GROWTH | `launch-experiment` | Diseño y medición de lanzamientos y campañas | No |
| MARKETING_GROWTH | `competitor-signal-audit` | Comparación de alternativas con señales normalizadas | No |
| MARKETING_GROWTH | `marketplace-readiness` | Packaging, metadata, licencia, smoke checks y submission | No |

## Criterios de incorporación al core

Solo entraron al core las capacidades que deben ocurrir en casi toda modificación del sistema y que reducen riesgo transversal:

1. **Evaluar** el comportamiento antes de confiar en él.
2. **Observar** ejecuciones sin capturar secretos innecesarios.
3. **Inspeccionar** skills y MCP antes de instalarlos o conectarlos.
4. **Cerrar releases** con evidencia y rollback.

Históricamente el core pasó de 32 a **37 skills** en esta auditoría. La versión 6.1.0 lo amplía posteriormente a **45 skills invariantes**; `docs/CORE-EXECUTION-SUITE.md` es la fuente de verdad del estado actual.

## Regla de mantenimiento

Para una futura incorporación externa: fijar commit/tag, comprobar licencia, leer todos los `SKILL.md` y scripts, ejecutar el validador local, registrar origen y actualizar este informe. Un ranking, número de estrellas, install count o lanzamiento en Product Hunt es una señal de descubrimiento; no es una aprobación de seguridad ni de calidad.

## Fuentes adicionales revisadas — 2026-12-09

La siguiente lista se contrastó contra el catálogo local antes de incorporar contenido nuevo:

| Fuente | Cobertura actual | Brecha o decisión |
|---|---|---|
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Parcial: el catálogo ya contiene 14 skills `remotion-*` | Falta conservar versión, commit y procedencia oficial por entrada; el upstream ofrece instalación propia y un router `remotion-best-practices`. |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | Parcial: 10 skills GSAP locales | Falta mapearlas al repo oficial y distinguir best practices, plugins y compatibilidad. |
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | Parcial: existe `lottie` | Falta procedencia/versionado y cobertura explícita de timing, easing y choreography. |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | No cubierta como pack | Candidato prioritario: 28 workflows Blender, targets multi-agente, CLI npm, validación y QA; requiere revisión de licencia, scripts y runtime Blender antes de incluirlo. |
| [Anatomy](https://skills.wheresryan.sh/anatomy) | No cubierta | Skill creativa especializada para explicar sistemas mediante figuras isométricas interactivas; requiere una incorporación original o fuente fijada. |
| [anthropics/skills](https://github.com/anthropics/skills) (`algorithmic-art`, `canvas-design`, `frontend-design`, `pptx`, `webapp-testing`) | Cubierta | Ya existe representación local; falta mostrar `repository`, `path`, `commit` y licencia en el catálogo enriquecido. |
| [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Cubierta como `ui-ux-pro-max` | Mantenerlo como fuente rastreable, no duplicar nombres sin alias/procedencia. |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Parcial: hay skills de marketing con nombres coincidentes | Falta un mapa de versiones y sus guías de integración; no asumir que coincidencia de nombre equivale a igualdad de contenido. |

Decisión: los packs no cubiertos quedan como candidatos de la próxima ola. La versión actual prioriza procedencia, lock/hash, filtros y auditoría para poder incorporarlos de forma reproducible y segura.

## Cierre de brechas — 2026-12-11

La siguiente ampliación resuelve las cuatro brechas priorizadas sin copiar contenido de terceros:

| Fuente | Resolución local | Estado |
|---|---|---|
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | 18 lanes locales: router de 28 capacidades, CLI/headless, producción, exportación, pipeline, QA y recetas; categoría `CREATIVE_3D` | Cubierta como capa original; Blender y MCP siguen siendo opcionales |
| [Anatomy](https://skills.wheresryan.sh/anatomy) | `INTERACTIVE_EXPLAINERS` con modelo determinista, SVG/WebGL opcional, accesibilidad, auditoría, anatomía educativa y exportación imprimible | Cubierta como categoría nueva; sin figuras ni texto redistribuido |
| [Remotion Skills](https://github.com/remotion-dev/remotion/blob/main/packages/skills/README.md) | Registro de 14 skills oficiales, dos extensiones locales, router de versión/lockfile, estados de compatibilidad y plan de instalación sin side effect | Cubierta; `remotion-elements` y `remotion-license` añadidas |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Registro de fuentes/aliases/guías, auditoría de freshness/secretos, versionado conservador y trace redacted por ejecución | Cubierta como gobernanza metadata-only; coincidencias nominales siguen `unverified` |

Los nuevos paquetes no entran en el Core Always-First de 45 skills. Se cargan bajo demanda para no aumentar el coste de contexto. El paquete npm incluye selectivamente estas capas de integración, no los 3.600+ documentos completos.
