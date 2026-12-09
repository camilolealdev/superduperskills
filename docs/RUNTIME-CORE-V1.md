# Runtime Core v1

Runtime Core convierte el catálogo de skills en una ejecución configurable y
provider-neutral. Su primera versión prepara un plan auditable y un contexto
mínimo listo para enviar a cualquier adaptador de modelo. No realiza llamadas
remotas ni guarda credenciales.

## Uso rápido

Desde la raíz del repo:

```bash
python scripts/runtime_core.py plan "revisa esta API y prepara pruebas" --profile balanced
python scripts/runtime_core.py plan "resume estos requisitos" --profile low-cost --json
python scripts/runtime_core.py doctor --json
python scripts/superduper_cli.py runtime plan "diseña un flujo seguro" --profile quality
```

También queda disponible como:

```bash
npm run runtime -- plan "revisa el repositorio" --profile balanced
```

## Flujo

```text
solicitud
  -> perfil
  -> selección mínima de skills
  -> compilación de contexto
  -> selección de proveedor por capacidades
  -> contrato de presupuesto
  -> salida lista para el adaptador
```

La capa no asume que OpenAI-compatible, Anthropic-compatible, Gemini, DeepSeek,
Qwen/DashScope o un endpoint local tengan las mismas capacidades. El registro
de proveedores debe declarar explícitamente contexto, herramientas, JSON,
visión, caché, idiomas, residencia, límites y economía. Los datos de costes y
modelos son configuración verificable, no hechos permanentes embebidos en el
código.

## Perfiles incluidos

- `fast`: contexto pequeño, baja latencia, pocas herramientas.
- `balanced`: opción general con validación estructural y evidencia externa.
- `quality`: más contexto, reintentos controlados y revisión cruzada opcional.
- `private`: solo proveedores declarados locales o dentro de una residencia aprobada.
- `low-cost`: caché y escalamiento únicamente tras fallar una compuerta.

En `private`, una capacidad local no verificada (por ejemplo JSON estructurado
o tool calling) produce `blocked`; nunca se sustituye silenciosamente por un
proveedor remoto.

Los perfiles viven en `config/profiles.yaml`. Las políticas globales viven en
`config/policies.yaml` y la matriz de proveedores sin secretos en
`config/providers.yaml`. Las claves se referencian mediante nombres de entorno
o un gestor externo; nunca se escriben en el repositorio.

## Contrato de salida

Cada plan contiene:

- `profile`: presupuesto y compuertas aplicadas.
- `provider`: proveedor elegido y capacidades declaradas.
- `skills`: selección explicable y puntuación de descubrimiento.
- `context`: paquete mínimo compilado.
- `budget`: límite de contexto y herramientas.
- `quality`: objetivo, evidencia y revisión cruzada.
- `cache_policy`: decisión abstracta; el adaptador traduce la semántica real.

La estimación de tokens es deliberadamente aproximada. El adaptador debe
reemplazarla por el tokenizador real del proveedor antes de ejecutar una
petición facturable.

## Reglas de integración

1. No cargar el catálogo completo para resolver una tarea.
2. No activar dos skills que resuelven el mismo objetivo sin una razón trazable.
3. No enviar datos sensibles a un proveedor cuya residencia no esté declarada.
4. No usar caché semántica para tareas con datos mutables o efectos laterales.
5. No declarar éxito desde una puntuación de juez cuando exista una aserción
   determinista disponible.
6. Si una capacidad del proveedor es `unknown`, el router debe detenerse o
   elegir otra ruta, nunca inferir compatibilidad.
7. Una salida inválida se repara una cantidad limitada de veces y luego escala o
   se declara bloqueada con evidencia.

## Validación local

```bash
python -m unittest discover -s tests -p "test_*.py"
python scripts/runtime_core.py doctor --json
```

El Runtime Core complementa, no reemplaza, `token-savings`, `context-mode`,
`agent-evaluation`, `agent-observability`, `agentshield` y las compuertas de
release existentes.
