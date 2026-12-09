# Claude Code Skills — Complete Inventory

> Generated from all installed skill repositories.
> Organized by domain for easy reference.

> **Nota de vigencia:** este documento fue curado a mano sobre una foto de **402** skills.
> El repo ahora bundlea **3,600+** skills (ver [`SKILLS-INDEX.md`](SKILLS-INDEX.md), regenerado
> por `scripts/build_index.py`). Las tablas de abajo siguen siendo útiles como mapa narrativo por
> dominio, pero para el conteo/listado exacto y actualizado usa `SKILLS-INDEX.md`.
>
> **Fuentes incorporadas:** `emilkowalski/skills` (14 skills de motion/diseño),
> `NVIDIA/skillspector` (`skill-inspector`), `Hainrixz/all-deploy` (`all-deploy`, `publish-website`).

---

## Actualización 2026 — Portal Radar

Se añadieron 15 skills locales originales después de revisar GitHub, skills.sh/Skills CLI, Anthropic, directorios curados y Product Hunt. Son wrappers de workflow; no redistribuyen contenido externo. La tabla de decisión y enlaces de origen está en [`docs/SKILL-PORTAL-AUDIT-2026.md`](docs/SKILL-PORTAL-AUDIT-2026.md).

| Categoría | Skills |
|---|---|
| AI_AGENTS | `agent-evaluation`, `agent-observability`, `agent-incident-review` |
| SECURITY_OWASP | `skill-security-review`, `mcp-security-review`, `agent-threat-model` |
| TESTING_QA | `pairwise-test-generation`, `api-contract-fuzzing`, `release-readiness` |
| ENGINEERING_PRACTICES | `repo-forensics`, `claims-audit`, `dependency-risk-audit` |
| MARKETING_GROWTH | `launch-experiment`, `competitor-signal-audit`, `marketplace-readiness` |
| RUNTIME_CORE | `skill-routing-contract`, `skill-pack-compiler`, `provider-capability-registry`, `model-policy-router`, `budget-aware-execution`, `context-relevance-pruner`, `structured-output-repair`, `evidence-grounding-gate` |
| RUNTIME_PROVIDER | `config-profile-manager`, `provider-adapter-normalizer`, `model-fallback-cascade`, `provider-health-monitor`, `local-model-fallback` |
| RUNTIME_TOKEN | `prefix-cache-optimizer`, `semantic-cache-policy`, `tool-call-minimizer` |
| RUNTIME_QUALITY | `multilingual-equivalence`, `cost-quality-benchmark`, `trace-replay-regression` |

---

## 1. FRONTEND & UI

### React / Next.js
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| react-expert | backend-skills | https://github.com/Jeffallan/claude-skills | React 18+ components, hooks, Suspense, Server Components|| react-patterns | frontend-jezweb | https://github.com/jezweb/claude-skills | React 19 perf, composition, re-render prevention|| nextjs-developer | backend-skills | https://github.com/Jeffallan/claude-skills | Next.js 14+ App Router, RSC, Server Actions, metadata|| shadcn-ui | frontend-jezweb | https://github.com/jezweb/claude-skills | Install/config shadcn/ui components|| tailwind-theme-builder | frontend-jezweb | https://github.com/jezweb/claude-skills | Tailwind v4 + shadcn/ui themed setup|| vite-flare-starter | frontend-jezweb | https://github.com/jezweb/claude-skills | Full-stack Cloudflare: React 19, Hono, D1, shadcn|
### Vue
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| vue-expert | backend-skills | https://github.com/Jeffallan/claude-skills | Vue 3 Composition API, Nuxt 3, Pinia, Vite|| vue-expert-js | backend-skills | https://github.com/Jeffallan/claude-skills | Vue 3 with JS only (no TS), JSDoc typing|
### Angular
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| angular-architect | backend-skills | https://github.com/Jeffallan/claude-skills | Angular 17+ standalone, NgRx, RxJS patterns|
### Mobile
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| react-native | frontend-jezweb | https://github.com/jezweb/claude-skills | RN/Expo perf, Reanimated, navigation|| react-native-expert | backend-skills | https://github.com/Jeffallan/claude-skills | RN/Expo, FlatList, native modules, platform code|| flutter-expert | backend-skills | https://github.com/Jeffallan/claude-skills | Flutter 3+, Riverpod/Bloc, GoRouter|| mobile-native | emilkowalski | https://github.com/emilkowalski/skills | Make a web app feel native on a phone (PWA/touch CSS)|
### Design Systems & Tokens
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| frontend-design | impeccable | https://github.com/pbakaus/impeccable | Production-grade interfaces, avoids generic AI|| design-system (ckm) | ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Token architecture, component specs|| design-system (jezweb) | frontend-jezweb | https://github.com/jezweb/claude-skills | Extract full design system from website/screenshot|| normalize | impeccable | https://github.com/pbakaus/impeccable | Realign UI to design system standards|| extract | impeccable | https://github.com/pbakaus/impeccable | Extract components/tokens into design system|| color-palette | frontend-jezweb | https://github.com/jezweb/claude-skills | Accessible palettes from brand hex, Tailwind v4 CSS|| icon-set-generator | frontend-jezweb | https://github.com/jezweb/claude-skills | Cohesive SVG icon packs|| favicon-gen | frontend-jezweb | https://github.com/jezweb/claude-skills | All favicon formats from logo/text/brand|
### Design Enhancement Suite
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| teach-impeccable | impeccable | https://github.com/pbakaus/impeccable | One-time design context setup|| bolder | impeccable | https://github.com/pbakaus/impeccable | Amplify safe/boring designs|| quieter | impeccable | https://github.com/pbakaus/impeccable | Tone down aggressive designs|| distill | impeccable | https://github.com/pbakaus/impeccable | Strip to essence, remove complexity|| colorize | impeccable | https://github.com/pbakaus/impeccable | Add strategic color to monochrome UIs|| typeset | impeccable | https://github.com/pbakaus/impeccable | Fix typography hierarchy & readability|| arrange | impeccable | https://github.com/pbakaus/impeccable | Fix layout, spacing, visual rhythm|| animate | impeccable | https://github.com/pbakaus/impeccable | Purposeful animations & micro-interactions|| delight | impeccable | https://github.com/pbakaus/impeccable | Moments of joy, personality|| polish | impeccable | https://github.com/pbakaus/impeccable | Final quality pass before shipping|| overdrive | impeccable | https://github.com/pbakaus/impeccable | Technically ambitious: shaders, springs, scroll|| clarify | impeccable | https://github.com/pbakaus/impeccable | Improve UX copy, error messages, labels|| harden | impeccable | https://github.com/pbakaus/impeccable | Error handling, i18n, edge cases|| adapt | impeccable | https://github.com/pbakaus/impeccable | Responsive design, breakpoints, fluid layouts|| optimize (impeccable) | impeccable | https://github.com/pbakaus/impeccable | UI perf: loading, rendering, animations, bundles|| critique | impeccable | https://github.com/pbakaus/impeccable | UX evaluation with quantitative scoring|| audit (impeccable) | impeccable | https://github.com/pbakaus/impeccable | WCAG a11y, perf, theming, responsive, anti-patterns|| ui-ux-pro-max | user-local | - | UI/UX design intelligence database|| ckm:design | ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Comprehensive design: logos, banners, icons, slides, brand identity|| ckm:ui-styling | ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | shadcn/ui + Radix + Tailwind accessible UIs|| ckm:brand | ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Brand voice, visual identity, messaging|| ckm:banner-design | ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Social/ads/web/print banners, 22 styles|| ckm:slides | ui-ux-pro-max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | HTML presentations with Chart.js|
### Motion & Interface Craft (Emil Kowalski)
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| emil-design-eng | emilkowalski | https://github.com/emilkowalski/skills | UI polish philosophy, component craft|| apple-design | emilkowalski | https://github.com/emilkowalski/skills | Apple-style fluid motion, gestures, materials|| animate | emilkowalski | https://github.com/emilkowalski/skills | Build an animation from scratch (decisions + impl.)|| animate-expo | emilkowalski | https://github.com/emilkowalski/skills | React Native / Expo animation & gestures|| animation-vocabulary | emilkowalski | https://github.com/emilkowalski/skills | Name a motion effect precisely|| review-animations | emilkowalski | https://github.com/emilkowalski/skills | Review existing animation code (read-only)|| improve-animations | emilkowalski | https://github.com/emilkowalski/skills | Prioritized motion audit + implementation plans|| find-animation-opportunities | emilkowalski | https://github.com/emilkowalski/skills | Find where animation is missing (read-only)|| break-ui | emilkowalski | https://github.com/emilkowalski/skills | Break UI with worst-case data + report fixes|| ask-sonner | emilkowalski | https://github.com/emilkowalski/skills | Sonner toasts: promise/loading, theming, positioning|| pick-ui-library | emilkowalski | https://github.com/emilkowalski/skills | Choose a component library with real criteria|
---

## 2. BACKEND & API

### Languages & Frameworks
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| nodejs-backend-patterns | agents |  | Express/Fastify servers, middleware, auth, DB|| nodejs-best-practices | agents |  | Node.js principles, framework selection, async|| nestjs-expert | backend-skills | https://github.com/Jeffallan/claude-skills | NestJS modules, DI, guards, TypeORM, GraphQL|| fastapi-expert | backend-skills | https://github.com/Jeffallan/claude-skills | FastAPI, Pydantic v2, async SQLAlchemy, JWT|| django-expert | backend-skills | https://github.com/Jeffallan/claude-skills | Django ORM, DRF serializers, JWT auth|| laravel-specialist | backend-skills | https://github.com/Jeffallan/claude-skills | Eloquent, Sanctum, Horizon, Livewire, Pest|| rails-expert | backend-skills | https://github.com/Jeffallan/claude-skills | Rails 7+, Turbo, Active Record, Sidekiq, RSpec|| spring-boot-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | Spring Boot 3.x, Security 6, JPA, WebFlux|| springboot-patterns | backend-skills | https://github.com/Jeffallan/claude-skills | Spring Boot DDD architecture, repositories, caching|| springboot-security | ecc-security-skills | https://github.com/affaan-m/everything-claude-code | Spring Security 6, JWT, CSRF, RBAC, SecurityFilterChain|| dotnet-core-expert | backend-skills | https://github.com/Jeffallan/claude-skills | .NET 8 minimal APIs, EF Core, CQRS, AOT|| csharp-developer | backend-skills | https://github.com/Jeffallan/claude-skills | C#, ASP.NET Core, Blazor, EF Core, SignalR|| golang-pro | backend-skills | https://github.com/Jeffallan/claude-skills | Go concurrency, gRPC, pprof, idiomatic Go|| rust-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | Rust ownership, async tokio, FFI, traits|| python-pro | backend-skills | https://github.com/Jeffallan/claude-skills | Python 3.11+, type hints, async, pytest, mypy|| typescript-pro | backend-skills | https://github.com/Jeffallan/claude-skills | Advanced generics, tRPC, type guards, branded types|| javascript-pro | backend-skills | https://github.com/Jeffallan/claude-skills | ES2023+, async/await, ESM, Node.js APIs|| kotlin-specialist | backend-skills | https://github.com/Jeffallan/claude-skills | Coroutines, Flow, KMP, Compose, Ktor|| swift-expert | backend-skills | https://github.com/Jeffallan/claude-skills | SwiftUI, async/await, actors, Vapor, Combine|| php-pro | backend-skills | https://github.com/Jeffallan/claude-skills | PHP 8.3+, Laravel, Symfony, PHPStan, Pest|| java-architect | backend-skills | https://github.com/Jeffallan/claude-skills | Spring Boot 3.x, WebFlux, JPA, Security|| write-swift | emilkowalski | https://github.com/emilkowalski/skills | Modern Swift: value types, Swift 6 concurrency, ARC|
### Architecture & Design
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| architecture-designer | backend-skills | https://github.com/Jeffallan/claude-skills | System diagrams, ADRs, tech trade-offs|| microservices-architect | backend-skills | https://github.com/Jeffallan/claude-skills | DDD, saga, event sourcing, CQRS, service mesh|| api-designer | backend-skills | https://github.com/Jeffallan/claude-skills | REST/GraphQL APIs, OpenAPI, pagination, error handling|| graphql-architect | backend-skills | https://github.com/Jeffallan/claude-skills | Schema design, Apollo Federation, DataLoader|| websocket-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | Socket.IO, Redis scaling, presence, rooms|| fullstack-guardian | backend-skills | https://github.com/Jeffallan/claude-skills | Security-focused fullstack: auth, validation, SQLi prevention|| secure-code-guardian | backend-skills | https://github.com/Jeffallan/claude-skills | OWASP Top 10, JWT, bcrypt, CSP, CORS|| spec-miner | backend-skills | https://github.com/Jeffallan/claude-skills | Reverse-engineer legacy/undocumented codebases|| legacy-modernizer | backend-skills | https://github.com/Jeffallan/claude-skills | Strangler fig, monolith decomposition, migration roadmaps|| cli-developer | backend-skills | https://github.com/Jeffallan/claude-skills | CLI tools, argparse, progress bars, shell completions|
### Databases & Query
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| postgres-pro | backend-skills | https://github.com/Jeffallan/claude-skills | EXPLAIN, JSONB, VACUUM, replication, extensions|| database-optimizer | backend-skills | https://github.com/Jeffallan/claude-skills | Query optimization, indexing, partitioning, lock resolution|| sql-pro | backend-skills | https://github.com/Jeffallan/claude-skills | Complex queries, window functions, CTEs, EXPLAIN|| supabase-postgres-best-practices | skills | https://github.com/supabase/agent-skills | Postgres perf from Supabase|| supabase | skills | https://github.com/supabase/agent-skills | Full Supabase: Auth, DB, Edge Functions, Realtime, Storage|| d1-migration | frontend-jezweb | https://github.com/jezweb/claude-skills | Cloudflare D1 migration workflow|| d1-drizzle-schema | frontend-jezweb | https://github.com/jezweb/claude-skills | Drizzle ORM schemas for D1|| db-seed | frontend-jezweb | https://github.com/jezweb/claude-skills | Realistic seed data from schemas|
---

## 3. CLOUD & INFRASTRUCTURE

### Cloudflare
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| cloudflare-worker-builder | frontend-jezweb | https://github.com/jezweb/claude-skills | Hono + Vite Workers scaffold|| cloudflare-api | frontend-jezweb | https://github.com/jezweb/claude-skills | REST API for DNS, cache, WAF, R2, KV, D1, Queues|| hono-api-scaffolder | frontend-jezweb | https://github.com/jezweb/claude-skills | Hono routes, Zod validation, typed bindings|| tanstack-start | frontend-jezweb | https://github.com/jezweb/claude-skills | Full-stack TanStack Start on Cloudflare Workers|| vite-flare-starter | frontend-jezweb | https://github.com/jezweb/claude-skills | Clone + deploy full-stack CF app template|
### Docker & Containers
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| docker | skills |  | Container-based dev for npm, build, servers|| devops-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | Dockerfiles, CI/CD, K8s manifests, Terraform|| ln-731-docker-generator | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Dockerfile + docker-compose generation|| ln-783-container-launcher | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Build + launch containers with health verification|
### Kubernetes & Cloud
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| kubernetes-specialist | backend-skills | https://github.com/Jeffallan/claude-skills | Deployments, RBAC, NetworkPolicies, Helm, GitOps|| cloud-architect | backend-skills | https://github.com/Jeffallan/claude-skills | AWS/Azure/GCP migrations, Well-Architected, cost optimization|| terraform-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | IaC modules, state management, multi-env|
### Monitoring & SRE
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| monitoring-expert | backend-skills | https://github.com/Jeffallan/claude-skills | Prometheus/Grafana, logging, tracing, k6 load testing|| sre-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | SLOs, error budgets, incident response, capacity planning|| chaos-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | Chaos experiments, failure injection, game days|
### Deploy & Hosting
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| all-deploy | all-deploy | https://github.com/Hainrixz/all-deploy | Detect stack and deploy (Vercel/Railway/Docker/SSH) after pre-deploy audit|| publish-website | all-deploy | https://github.com/Hainrixz/all-deploy | Publish a static site for free, no terminal|
---

## 4. PLANNING & AGILE PIPELINE (ln-* series)

All housed under `backend-arch/skills-catalog/`. This is a **complete Agile delivery pipeline**:

| Phase | Skill | Purpose |
|-------|-------|---------|
| **Discovery** | ln-200-scope-decomposer | Scope â†’ Epics + Stories + RICE |
| | ln-201-opportunity-discoverer | Traffic-First KILL funnel for growth opportunities |
| **Epic** | ln-210-epic-coordinator | Decompose scope into 3-7 Epics |
| | ln-222-story-replanner | Replan Stories when Epic changes |
| **Story** | ln-220-story-coordinator | Create/replan 5-10 Stories per Epic |
| | ln-221-story-creator | 9-section Story docs with INVEST validation |
| | ln-230-story-prioritizer | RICE score Stories for sprint planning |
| | ln-500-story-quality-gate | Quality gate: PASS/CONCERNS/FAIL/WAIVED |
| **Task** | ln-300-task-coordinator | Story â†’ optimal task plan (1-8 tasks) |
| | ln-301-task-creator | Create tasks from templates in Linear |
| | ln-302-task-replanner | KEEP/UPDATE/OBSOLETE/CREATE task sync |
| **Execute** | ln-400-story-executor | Execute Story tasks by priority |
| | ln-401-task-executor | Implementation tasks (Todoâ†’In Progressâ†’To Review) |
| | ln-402-task-reviewer | Review tasks, set Done or To Rework |
| | ln-403-task-rework | Fix rejected tasks from reviewer feedback |
| | ln-404-test-executor | Execute test tasks with risk-based limits |
| **Quality** | ln-510-quality-coordinator | Aggregate quality checks |
| | ln-511-code-quality-checker | DRY/KISS/YAGNI, Code Quality Score |
| | ln-512-tech-debt-cleaner | Auto-fix low-risk debt (>=90% confidence) |
| | ln-513-regression-checker | Run test suite after implementation |
| | ln-514-test-log-analyzer | Classify errors, map stack traces |
| **Test** | ln-520-test-planner | Research + manual + automated test planning |
| | ln-521-test-researcher | Real-world problems, competitor solutions |
| | ln-522-manual-tester | Execute manual test scripts |
| | ln-523-auto-test-planner | Risk-Based automated test planning |
| **Audit** | ln-610-docs-auditor | Documentation quality audit |
| | ln-620-codebase-auditor | Full codebase audit coordination |
| | ln-630-test-auditor | Complete test suite audit |
| | ln-640-pattern-evolution-auditor | Architectural pattern compliance |
| | ln-650-persistence-performance-auditor | Data layer performance audit |
| **Bootstrap** | ln-700-project-bootstrap | Production-ready project scaffold |
| | ln-720-structure-migrator | Clean Architecture structure |
| | ln-721-frontend-restructure | React component architecture |
| | ln-722-backend-generator | .NET Clean Architecture from entities |
| **DevOps** | ln-730-devops-setup | Docker + CI/CD + env config |
| | ln-731-docker-generator | Dockerfile + compose |
| | ln-732-cicd-generator | GitHub Actions CI |
| | ln-733-env-configurator | .env + secrets protection |
| **Quality Infra** | ln-740-quality-setup | Linters + pre-commit + test infra |
| | ln-741-linter-configurator | ESLint, Prettier, Ruff, mypy |
| | ln-742-precommit-setup | Husky, lint-staged, commitlint |
| | ln-743-test-infrastructure | Vitest, xUnit, pytest setup |
| **Security** | ln-760-security-setup | Secrets + dependency scanning |
| | ln-761-secret-scanner | Hardcoded secrets detection |
| **Crosscutting** | ln-770-crosscutting-setup | Logging + errors + CORS + health + docs |
| | ln-771-logging-configurator | Serilog/structlog JSON logging |
| | ln-772-error-handler-setup | Global exception middleware |
| | ln-773-cors-configurator | CORS policy dev/prod |
| | ln-774-healthcheck-setup | K8s readiness/liveness/startup probes |
| | ln-775-api-docs-generator | Swagger/OpenAPI docs |
| **Docs** | ln-100-documents-pipeline | Complete project documentation system |
| | ln-110-project-docs-coordinator | Project docs with type detection |
| | ln-111-root-docs-creator | AGENTS.md, CLAUDE.md, docs/README |
| | ln-112-project-core-creator | Requirements, architecture, patterns catalog |
| | ln-113-backend-docs-creator | API spec + DB schema docs |
| | ln-114-frontend-docs-creator | Design guidelines + WCAG 2.1 |
| | ln-115-devops-docs-creator | Infrastructure + runbook docs |
| | ln-120-reference-docs-creator | ADRs, guides, manuals |
| | ln-130-tasks-docs-creator | Kanban board + workflow rules |
| | ln-140-test-docs-creator | Testing strategy + README |
| | ln-160-docs-skill-extractor | Docs â†’ .claude/commands skills |
| | ln-161-skill-creator | Procedural docs â†’ skill files |
| | ln-162-skill-reviewer | Skill quality review (D1-D11 + M1-M6) |
| **Pipeline** | ln-1000-pipeline-orchestrator | Full Story pipeline: tasksâ†’validationâ†’quality |

---

## 5. CODE QUALITY & AUDITING

### Code Review & Principles
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| code-reviewer | backend-skills | https://github.com/Jeffallan/claude-skills | Bugs, security, N+1, code smells, PR review|| ln-623-code-principles-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | DRY, KISS/YAGNI, error handling, DI|| ln-624-code-quality-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Cyclomatic complexity, nesting, god classes|| ln-625-dependencies-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Outdated deps, unused, CVEs|| ln-626-dead-code-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Unreachable code, unused imports, commented code|| ln-627-observability-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Logging, health checks, metrics, tracing|| ln-628-concurrency-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Async races, thread safety, deadlocks, TOCTOU|| ln-629-lifecycle-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Bootstrap, shutdown, cleanup, signal handling|| ln-641-pattern-analyzer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Single pattern compliance/completeness/quality|
### Architecture Auditing
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| ln-642-layer-boundary-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Layer violations, transaction boundaries|| ln-643-api-contract-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Layer leakage, missing DTOs, error contracts|| ln-644-dependency-graph-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Cycles, boundary rules, coupling metrics|| ln-645-open-source-replacer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Custom modules â†’ OSS replacement candidates|| ln-646-project-structure-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | File hygiene, ignore files, naming|| ln-647-env-config-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Env var sync, missing defaults|| ln-651-query-efficiency-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | N+1, over-fetching, missing bulk ops|| ln-652-transaction-correctness-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Scope, rollback, long-held transactions|| ln-653-runtime-performance-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Blocking IO in async, string concat in loops|| ln-654-resource-lifecycle-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Session scope, pool config, resource leaks|
### Performance
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| ln-810-performance-optimizer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Multi-cycle profiling + bottleneck analysis|| ln-811-performance-profiler | backend-arch | https://github.com/levnikolaevich/claude-code-skills | CPU, memory, I/O metrics|| ln-812-optimization-researcher | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Benchmarks + optimization hypotheses|| ln-813-optimization-plan-validator | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Multi-agent review of optimization plan|| ln-814-optimization-executor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Keep/discard testing loop|
### Dependency Management
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| ln-820-dependency-optimization-coordinator | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Project-wide dependency upgrades|| ln-821-npm-upgrader | backend-arch | https://github.com/levnikolaevich/claude-code-skills | npm/yarn/pnpm upgrade with breaking change handling|| ln-822-nuget-upgrader | backend-arch | https://github.com/levnikolaevich/claude-code-skills | .NET NuGet upgrade with breaking change handling|| ln-823-pip-upgrader | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Python pip/poetry upgrade with breaking change handling|| ln-830-code-modernization-coordinator | backend-arch | https://github.com/levnikolaevich/claude-code-skills | OSS replacement + bundle optimization|| ln-831-oss-replacer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Custom â†’ OSS with atomic keep/discard|| ln-832-bundle-optimizer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Tree-shaking, code splitting|
---

## 6. TESTING

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| test-master | backend-skills | https://github.com/Jeffallan/claude-skills | Unit, integration, E2E test generation|| vitest | frontend-jezweb | https://github.com/jezweb/claude-skills | Vitest setup, config, Jest migration|| playwright-expert | backend-skills | https://github.com/Jeffallan/claude-skills | E2E tests, page objects, visual regression|| testcontainers-dotnet | testcontainers | https://github.com/testcontainers/claude-skills | .NET integration tests with Docker|| testcontainers-go | testcontainers | https://github.com/testcontainers/claude-skills | Go integration tests with Docker|| debugging-wizard | backend-skills | https://github.com/Jeffallan/claude-skills | Error parsing, stack trace analysis, root cause|

### Dynamic Security & Autonomous Penetration Testing (Strix)
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| penetration-testing-with-strix | strix-security-skills | https://github.com/usestrix/strix | Red-team multi-agent pentesting, PoC exploit generation|| ci-security-scanning-with-strix | strix-security-skills | https://github.com/usestrix/strix | Automated regression pentesting in CI/CD pipelines|| fix-security-vulnerabilities-with-strix | strix-security-skills | https://github.com/usestrix/strix | Automated vulnerability patching verified by exploit replay|| managed-pentesting-with-strix | strix-security-skills | https://github.com/usestrix/strix | Enterprise pentest orchestration & executive compliance reports|| agentshield | ecc-security-skills | https://github.com/affaan-m/everything-claude-code | Security guardrails against prompt injection & data exfiltration|
---

## 7. DOCUMENTATION

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| code-documenter | backend-skills | https://github.com/Jeffallan/claude-skills | Docstrings, OpenAPI, JSDoc, doc portals|| project-docs | frontend-jezweb | https://github.com/jezweb/claude-skills | ARCHITECTURE.md, API_ENDPOINTS.md, DATABASE_SCHEMA.md|| app-docs | frontend-jezweb | https://github.com/jezweb/claude-skills | User docs with screenshots via browser automation|| ln-613-code-comments-auditor | backend-arch | https://github.com/levnikolaevich/claude-code-skills | WHY-not-WHAT docstring quality|| ln-614-docs-fact-checker | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Verify paths, versions, configs in .md|
---

## 8. GIT & GITHUB

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| git-commit | git-cicd | https://github.com/fvadicamo/dev-agent-skills | Conventional Commits with type/scope/subject|| git-workflow | frontend-jezweb | https://github.com/jezweb/claude-skills | PR prep, branch cleanup, merge conflict resolution|| github-pr-creation | git-cicd | https://github.com/fvadicamo/dev-agent-skills | Create PRs with validation + task tracking|| github-pr-review | git-cicd | https://github.com/fvadicamo/dev-agent-skills | Resolve PR review comments|| github-pr-merge | git-cicd | https://github.com/fvadicamo/dev-agent-skills | Merge PRs with pre-merge validation|| github-release | frontend-jezweb | https://github.com/jezweb/claude-skills | Sanitize, tag, publish GitHub releases|| fork-discipline | frontend-jezweb | https://github.com/jezweb/claude-skills | Audit core/client boundary in multi-client projects|
---

## 9. SEO

### Full Audits
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| seo | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Comprehensive SEO orchestrator â€” full site audits|| seo-audit | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Crawl 500 pages, 10 specialists, health score|| seo-technical | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Crawlability, indexability, CWV, security, JS rendering|| seo-page | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Single-page deep analysis|| seo-content | seo-agrici | https://github.com/AgriciDaniel/claude-seo | E-E-A-T quality, AI citation readiness|| seo-images | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Alt text, sizes, formats, responsive, lazy loading|| seo-local | seo-agrici | https://github.com/AgriciDaniel/claude-seo | GBP, NAP, citations, reviews, local schema|| seo-maps | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Geo-grid rank tracking, GBP audit, review intelligence|| seo-backlinks | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Link profile, toxic links, competitor gap (DataForSEO)|| seo-hreflang | seo-agrici | https://github.com/AgriciDaniel/claude-seo | International SEO, hreflang validation|| seo-sitemap | seo-agrici | https://github.com/AgriciDaniel/claude-seo | XML sitemap analysis & generation|| seo-programmatic | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Template pages, URL patterns, thin content prevention|| seo-google | seo-agrici | https://github.com/AgriciDaniel/claude-seo | GSC, PageSpeed, CrUX, Indexing API, GA4 organic|| technical-seo-checker | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | CWV, crawl, indexing, mobile, speed|| on-page-seo-auditor | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Titles, headers, images, links with scored report|| domain-authority-auditor | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | 40-item CITE domain audit, trust scoring|| content-quality-auditor | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | 80-item CORE-EEAT publish-readiness gate|
### On-Page & Content
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| meta-optimizer | seo-ccforseo | https://github.com/ccforseo/seo-claude-code-skills | Title + meta description CTR optimization|| meta-tags-optimizer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | OG, Twitter cards, title A/B variations|| schema-markup-generator | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | JSON-LD for FAQ, HowTo, Article, Product, LocalBusiness|| schema-gen | seo | https://github.com/ccforseo/seo-claude-code-skills | JSON-LD for any page type|| seo-schema | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Detect, validate, generate Schema.org|| seo-content-writer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | SEO blog posts with keyword targeting|| geo-content-optimizer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Optimize for ChatGPT, Perplexity, AI Overviews|| ai-seo | skills | https://github.com/coreyhaines31/marketingskills | AI search optimization, LLM citations|| seo-geo | seo-agrici | https://github.com/AgriciDaniel/claude-seo | AI Overviews, GEO, brand mention signals, llms.txt|| ai-visibility | seo-ccforseo | https://github.com/ccforseo/seo-claude-code-skills | Check brand in AI answers across 6 platforms|| content-brief | seo-ccforseo | https://github.com/ccforseo/seo-claude-code-skills | SEO brief from target keyword with AEO blocks|| content-gap-analysis | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Topics competitors cover that you don't|| content-refresher | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Refresh outdated posts with freshness signals|| internal-links | seo-ccforseo | https://github.com/ccforseo/seo-claude-code-skills | Orphan pages, anchor text, hub-spoke topology|| internal-linking-optimizer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Site architecture, authority distribution|| cannibalization | seo-ccforseo | https://github.com/ccforseo/seo-claude-code-skills | Keyword cannibalization from GSC + SERP|| keyword-cluster | seo-ccforseo | https://github.com/ccforseo/seo-claude-code-skills | Cluster keywords by intent + topic|| keyword-research | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Volume, difficulty, intent, topic clusters|| serp-analysis | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Ranking factors, features, AI overviews|| competitor-analysis | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Why competitors outrank you|| entity-optimizer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Knowledge Graph, Wikidata brand presence|
### Strategy & Planning
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| seo-plan | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Strategic planning, industry templates|| programmatic-seo | skills | https://github.com/coreyhaines31/marketingskills | Template pages at scale|| site-architecture | skills | https://github.com/coreyhaines31/marketingskills | Page hierarchy, navigation, URL structure|| content-strategy | skills | https://github.com/coreyhaines31/marketingskills | Content planning, topic clusters, editorial calendar|| schema | skills | https://github.com/coreyhaines31/marketingskills | JSON-LD structured data|| performance-reporter | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Dashboards for stakeholders, executives|| rank-tracker | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Keyword ranking tracking over time|| alert-manager | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Automated ranking/traffic/technical alerts|| backlink-analyzer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Link authority, toxic links, building opportunities|| memory-management | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | Persist campaign context across sessions|
### Data APIs
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| seo-dataforseo | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Live SERP, keyword volume, backlinks, AI visibility|| seo-firecrawl | seo-agrici | https://github.com/AgriciDaniel/claude-seo | Full-site crawling, scraping, site mapping|| seo-image-gen | seo-agrici | https://github.com/AgriciDaniel/claude-seo | AI image gen for OG, blog heroes, schema images|
---

## 10. CONTENT & WRITING

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| copywriting | skills | https://github.com/coreyhaines31/marketingskills | Homepage, landing pages, pricing, product pages|| copy-editing | skills | https://github.com/coreyhaines31/marketingskills | Edit, review, improve/refresh existing copy|| lead-magnets | skills | https://github.com/coreyhaines31/marketingskills | Ebooks, cheat sheets, templates for email capture|| cold-email | skills | https://github.com/coreyhaines31/marketingskills | B2B cold outreach and follow-up sequences|| emails | skills | https://github.com/coreyhaines31/marketingskills | Drip campaigns, lifecycle emails, welcome series|| social | skills | https://github.com/coreyhaines31/marketingskills | LinkedIn, Twitter, Instagram, TikTok content|| social-media-posts | frontend-jezweb | https://github.com/jezweb/claude-skills | Platform-specific posts w/ character limits|| proposal-writer | frontend-jezweb | https://github.com/jezweb/claude-skills | Client proposals, SOWs, engagement letters|| strategy-document | frontend-jezweb | https://github.com/jezweb/claude-skills | SWOT, lean business plans, OKRs, competitive analysis|| resume-cover-letter | frontend-jezweb | https://github.com/jezweb/claude-skills | Tailored resumes, ATS-friendly, AU/US/UK formats|| award-application | frontend-jezweb | https://github.com/jezweb/claude-skills | Award submissions, grant applications|| content-brief | seo-ccforseo | https://github.com/ccforseo/seo-claude-code-skills | Writer-ready SEO briefs|| seo-content-writer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | SEO blog posts, landing pages|| geo-content-optimizer | seo-geo | https://github.com/aaron-he-zhu/seo-geo-claude-skills | AI citation-optimized content|
### Business English Variants
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| us-business-english | frontend-jezweb | https://github.com/jezweb/claude-skills | American EN-US, direct, action-oriented|| uk-business-english | frontend-jezweb | https://github.com/jezweb/claude-skills | British EN-GB, polished, understated|| aussie-business-english | frontend-jezweb | https://github.com/jezweb/claude-skills | Australian EN-AU, warm, direct|| nz-business-english | frontend-jezweb | https://github.com/jezweb/claude-skills | New Zealand EN-NZ, warm, inclusive|
---

## 11. MARKETING & GROWTH

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| product-marketing | skills | https://github.com/coreyhaines31/marketingskills | Marketing context doc (.agents/product-marketing.md)|| marketing-ideas | skills | https://github.com/coreyhaines31/marketingskills | Brainstorm growth strategies for SaaS|| marketing-psychology | skills | https://github.com/coreyhaines31/marketingskills | Cognitive bias, persuasion, behavioral science|| competitors | skills | https://github.com/coreyhaines31/marketingskills | Comparison/alternative pages for SEO|| competitor-profiling | skills | https://github.com/coreyhaines31/marketingskills | Research + profile competitors from URLs|| co-marketing | skills | https://github.com/coreyhaines31/marketingskills | Partnership ideation, joint campaigns|| referrals | skills | https://github.com/coreyhaines31/marketingskills | Referral/affiliate program design|| community-marketing | skills | https://github.com/coreyhaines31/marketingskills | Discord/Slack/forum community strategy|| ads | skills | https://github.com/coreyhaines31/marketingskills | Google Ads, Meta, LinkedIn campaign strategy|| ad-creative | skills | https://github.com/coreyhaines31/marketingskills | Bulk ad copy generation for any platform|| launch | skills | https://github.com/coreyhaines31/marketingskills | Product Hunt, GTM, waitlist, launch checklist|| directory-submissions | skills | https://github.com/coreyhaines31/marketingskills | Submit to 100+ directories for backlinks|| image | skills | https://github.com/coreyhaines31/marketingskills | AI image generation, mockups, optimization|| aso | skills | https://github.com/coreyhaines31/marketingskills | App Store / Google Play optimization|| analytics | skills | https://github.com/coreyhaines31/marketingskills | GA4, GTM, Mixpanel, Segment, conversion tracking|| ab-testing | skills | https://github.com/coreyhaines31/marketingskills | Experiment design, hypothesis, statistical significance|| cro | skills | https://github.com/coreyhaines31/marketingskills | Conversion rate optimization for any page|| popups | skills | https://github.com/coreyhaines31/marketingskills | Exit intent, modals, slide-ins, banners|| signup | skills | https://github.com/coreyhaines31/marketingskills | Registration flow optimization|| paywalls | skills | https://github.com/coreyhaines31/marketingskills | In-app upgrade screens, feature gates|| pricing | skills | https://github.com/coreyhaines31/marketingskills | Pricing tiers, packaging, monetization strategy|| churn-prevention | skills | https://github.com/coreyhaines31/marketingskills | Cancel flows, save offers, dunning, win-back|| onboarding | skills | https://github.com/coreyhaines31/marketingskills | Post-signup activation, time-to-value|| free-tools | skills | https://github.com/coreyhaines31/marketingskills | Engineering-as-marketing: calculators, graders|| sales-enablement | skills | https://github.com/coreyhaines31/marketingskills | Decks, one-pagers, objection handling, demo scripts|| revops | skills | https://github.com/coreyhaines31/marketingskills | Lead scoring, routing, MQLâ†’SQL handoff|| customer-research | skills | https://github.com/coreyhaines31/marketingskills | ICP research, interview analysis, survey synthesis|
---

## 12. VIDEO, 3D & ANIMATION

### HyperFrames (Video Compositions)
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| hyperframes | skills | https://github.com/heygen-com/hyperframes | Video compositions, captions, TTS, audio-reactive|| hyperframes-cli | skills | https://github.com/heygen-com/hyperframes | CLI: init, lint, preview, render, transcribe|| hyperframes-media | skills | https://github.com/heygen-com/hyperframes | TTS (Kokoro), transcription (Whisper), bg removal (u2net)|| hyperframes-registry | skills | https://github.com/heygen-com/hyperframes | Install registry blocks/components|| website-to-hyperframes | skills | https://github.com/heygen-com/hyperframes | Capture website â†’ video from URL|| remotion-to-hyperframes | skills | https://github.com/heygen-com/hyperframes | Port Remotion React comps to HyperFrames HTML|
### Video: brag · HyperFrames · Remotion (synced 2026-10-12)
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------|
| brag, brag-slim | skills | https://github.com/latent-spaces/brag | Project/site → shareable launch video (music mp3s omitted) |
| hyperframes-core, -animation, -audio, -creative, -keyframes, -studio | skills | https://github.com/heygen-com/hyperframes | HyperFrames authoring, motion, audio, studio |
| media-use, motion-graphics, general-video, slideshow, embedded-captions | skills | https://github.com/heygen-com/hyperframes | Media, captions, decks, motion graphics |
| faceless-explainer, music-to-video, pr-to-video, product-launch-video, talking-head-recut | skills | https://github.com/heygen-com/hyperframes | Video recipes by use case |
| remotion-best-practices, -captions, -create, -docs, -interactivity, -maps, -markup, -multimedia, -render, -saas, -studio, -upgrade | skills | https://github.com/remotion-dev/remotion (packages/skills) | Official Remotion skills |

Updated in place: hyperframes, hyperframes-cli, hyperframes-registry, remotion-to-hyperframes, remotion-best-practices. Skipped: upstream `figma` (name collides with the existing, unrelated `figma` skill).

### Animation Libraries
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| gsap | skills | https://github.com/heygen-com/hyperframes | gsap.to/from/timeline in HyperFrames|| css-animations | skills | https://github.com/heygen-com/hyperframes | CSS keyframes in HyperFrames|| waapi | skills | https://github.com/heygen-com/hyperframes | Web Animations API (element.animate) in HyperFrames|| animejs | skills | https://github.com/heygen-com/hyperframes | Anime.js in HyperFrames|| three | skills | https://github.com/heygen-com/hyperframes | Three.js/WebGL in HyperFrames|| lottie | skills | https://github.com/heygen-com/hyperframes | Lottie/dotLottie in HyperFrames|| tailwind | skills | https://github.com/heygen-com/hyperframes | Tailwind v4 browser-runtime in HyperFrames|
### Video Production
| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| video | skills | https://github.com/coreyhaines31/marketingskills | AI video (Runway, Kling, Pika), AI avatar (HeyGen, Synthesia)|| walkthrough-video | frontend-jezweb | https://github.com/jezweb/claude-skills | App screenshot â†’ Remotion demo video|
---

## 13. AGENT PLATFORMS & INTEGRATIONS

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| voltagent-best-practices | skills | https://github.com/voltagent/skills | VoltAgent architecture patterns|| voltagent-docs-bundle | skills | https://github.com/voltagent/skills | Version-matched VoltAgent API docs|| create-voltagent | skills | https://github.com/voltagent/skills | CLI/manual VoltAgent project setup|| composio | skills | https://github.com/composiohq/skills | 1000+ external app integrations|| elevenlabs-agents | frontend-jezweb | https://github.com/jezweb/claude-skills | Voice AI agents with ElevenLabs Platform|| nemoclaw-setup | frontend-jezweb | https://github.com/jezweb/claude-skills | NVIDIA NemoClaw (sandboxed OpenClaw) on Linux|| pinokio | skills |  | Discover/launch apps via Pinokio|| gws-setup | frontend-jezweb | https://github.com/jezweb/claude-skills | Google Workspace CLI setup + 90+ agent skills|| gws-install | frontend-jezweb | https://github.com/jezweb/claude-skills | Quick gws install on additional machines|| google-apps-script | frontend-jezweb | https://github.com/jezweb/claude-skills | Sheets/Workspace automation scripts|| google-chat-messages | frontend-jezweb | https://github.com/jezweb/claude-skills | Send GChat messages via webhook|| mcp-builder | frontend-jezweb | https://github.com/jezweb/claude-skills | MCP servers with FastMCP (Python)|| mcp-developer | backend-skills | https://github.com/Jeffallan/claude-skills | MCP servers/clients, any SDK|| stripe-payments | frontend-jezweb | https://github.com/jezweb/claude-skills | Checkout, subscriptions, webhooks, customer portal|| parcel-tracking | frontend-jezweb | https://github.com/jezweb/claude-skills | Track AusPost, StarTrack, DHL, FedEx, etc.|| atlassian-mcp | backend-skills | https://github.com/Jeffallan/claude-skills | Jira + Confluence via MCP|
---

## 14. PROMPT ENGINEERING

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| prompt-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | Prompt templates, structured output, evaluation|| prompt-architect | backend-skills | https://github.com/Jeffallan/claude-skills | 27 research-backed frameworks across 7 intent categories|| prompt-improver | token-optimizer | https://github.com/severity1/claude-code-prompt-improver | Enrich vague prompts with research + clarification|| Prompt Coach | skills |  | Analyze Claude Code session logs for quality|| brains-trust | frontend-jezweb | https://github.com/jezweb/claude-skills | Multi-model second opinions, consensus, devil's advocate|| the-fool | backend-skills | https://github.com/Jeffallan/claude-skills | Devil's advocate, pre-mortem, red team|
---

## 15. AGENT TOOLS & UTILITIES

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| agent-browser | frontend-jezweb | https://github.com/jezweb/claude-skills | Browser automation: navigate, click, scrape, screenshot|| project-health | frontend-jezweb | https://github.com/jezweb/claude-skills | Project setup, audit, permissions, learnings capture|| deep-research | frontend-jezweb | https://github.com/jezweb/claude-skills | Explore codebases, competitors, plugin ecosystems|| team-update | frontend-jezweb | https://github.com/jezweb/claude-skills | Post updates to team chat, triage responses|| ux-audit | frontend-jezweb | https://github.com/jezweb/claude-skills | Dogfood web apps, document friction|| responsiveness-check | frontend-jezweb | https://github.com/jezweb/claude-skills | Test responsive breakpoints via browser automation|| design-review | frontend-jezweb | https://github.com/jezweb/claude-skills | Visual design quality review with screenshots|| onboarding-ux | frontend-jezweb | https://github.com/jezweb/claude-skills | Generate in-app guidance, empty states, tooltips|| product-showcase | frontend-jezweb | https://github.com/jezweb/claude-skills | Marketing site with screenshots, GIF walkthroughs|| landing-page | frontend-jezweb | https://github.com/jezweb/claude-skills | Self-contained HTML landing pages|| design-loop | frontend-jezweb | https://github.com/jezweb/claude-skills | Autonomous multi-page site builder|| roadmap | frontend-jezweb | https://github.com/jezweb/claude-skills | Plan + execute entire app builds phase by phase|| finding skills | skills |  | Find/install skills by description|| creating-skills | git-cicd | https://github.com/fvadicamo/dev-agent-skills | Create skills following best practices|| skill-creator | skills | https://github.com/composiohq/skills | Guide for creating effective skills|| skill-inspector | skillspector | https://github.com/NVIDIA/skillspector | Decide if a skill is safe to install (SkillSpector + semantic review)|| caveman | skills | https://github.com/JuliusBrussee/caveman | Ultra-compressed communication (-75% tokens)|
---

## 16. SHOPIFY

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| shopify-expert | backend-skills | https://github.com/Jeffallan/claude-skills | Themes, apps, Hydrogen, Storefront API, Liquid|| shopify-setup | frontend-jezweb | https://github.com/jezweb/claude-skills | CLI auth + Admin API access|| shopify-products | frontend-jezweb | https://github.com/jezweb/claude-skills | Create/manage products via Admin API|| shopify-content | frontend-jezweb | https://github.com/jezweb/claude-skills | Pages, blog posts, navigation, SEO metadata|
---

## 17. WORDPRESS

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| wordpress-pro | backend-skills | https://github.com/Jeffallan/claude-skills | Themes, plugins, Gutenberg blocks, WooCommerce, ACF|| wordpress-setup | frontend-jezweb | https://github.com/jezweb/claude-skills | WP-CLI SSH + REST API connection|| wordpress-elementor | frontend-jezweb | https://github.com/jezweb/claude-skills | Edit Elementor pages, manage templates|| wordpress-content | frontend-jezweb | https://github.com/jezweb/claude-skills | Posts, pages, media, categories, menus|
---

## 18. DATA, AI & ML

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| pandas-pro | backend-skills | https://github.com/Jeffallan/claude-skills | DataFrame manipulation, cleaning, aggregation|| spark-engineer | backend-skills | https://github.com/Jeffallan/claude-skills | Spark jobs, DataFrames, SQL, tuning|| ml-pipeline | backend-skills | https://github.com/Jeffallan/claude-skills | MLflow, Kubeflow, feature stores, model registry|| rag-architect | backend-skills | https://github.com/Jeffallan/claude-skills | Chunking, embeddings, vector stores, hybrid search|| fine-tuning-expert | backend-skills | https://github.com/Jeffallan/claude-skills | LoRA/QLoRA, PEFT, OpenAI fine-tuning, RLHF|| ai-image-generator | frontend-jezweb | https://github.com/jezweb/claude-skills | AI image gen via Gemini/GPT APIs|
---

## 19. EMBEDDED & SPECIALIZED

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| embedded-systems | backend-skills | https://github.com/Jeffallan/claude-skills | STM32, ESP32, FreeRTOS, RTOS, DMA, interrupt handlers|| game-developer | backend-skills | https://github.com/Jeffallan/claude-skills | Unity/Unreal, ECS, physics, multiplayer, shaders|| salesforce-developer | backend-skills | https://github.com/Jeffallan/claude-skills | Apex, LWC, SOQL, triggers, DX, CI/CD|| image-processing | frontend-jezweb | https://github.com/jezweb/claude-skills | Resize, convert, crop, optimize images (Pillow)|
---

## 20. ENVIRONMENT & DEV SETUP

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| ln-010-dev-environment-setup | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Install agents, MCP, sync configs|| ln-011-agent-installer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Install/update Codex CLI, Gemini CLI, Claude Code|| ln-012-mcp-configurator | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Install MCP packages, register servers|| ln-013-config-syncer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Sync configs across Claude Code / Gemini / Codex|| ln-014-agent-instructions-manager | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Create CLAUDE.md, AGENTS.md, GEMINI.md|| ln-015-hex-line-uninstaller | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Remove hex-line hooks + cached files|| ln-020-codegraph | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Code knowledge graph for dependency analysis|| ln-002-session-analyzer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Analyze session errors + improvement opportunities|| ln-001-push-all | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Commit + push all changes at once|| vercel-react-best-practices | skills | https://github.com/vercel-labs/agent-skills | React/Next.js perf from Vercel Engineering|
---

## 21. COMMUNITY MANAGEMENT

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------| ln-910-community-engagement | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Analyze community health, delegate tasks|| ln-911-github-triager | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Prioritized triage from open issues/PRs/discussions|| ln-912-community-announcer | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Compose + publish announcements|| ln-913-community-debater | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Launch RFC + debate discussions|| ln-914-community-responder | backend-arch | https://github.com/levnikolaevich/claude-code-skills | Answer unanswered discussions/issues|
---

## Skill Repository Map

| Directory | Focus Area |
|-----------|------------|
| `~/.agents/skills/` | Marketing, growth, HyperFrames, Supabase, agent platforms |
| `~/.config/opencode/skills/backend-arch/skills-catalog/` | Agile pipeline, audits, project bootstrap (ln-* series) |
| `~/.config/opencode/skills/backend-skills/skills/` | Language experts, testing, architecture, security |
| `~/.config/opencode/skills/frontend-jezweb/plugins/` | Frontend, Cloudflare, Shopify, WordPress, design, writing |
| `~/.config/opencode/skills/git-cicd/skills/` | Git workflow, GitHub PRs, skill creation |
| `~/.config/opencode/skills/seo-agrici/` | Full SEO audit pipeline (site, technical, content, maps) |
| `~/.config/opencode/skills/seo-ccforseo/` | AI visibility, content briefs, cannibalization, internal links |
| `~/.config/opencode/skills/seo-geo/` | SEO writing, schema, rank tracking, alerts |
| `~/.config/opencode/skills/impeccable/source/skills/` | Design system enhancement suite |
| `~/.config/opencode/skills/testcontainers/` | Testcontainers for .NET and Go |
| `~/.config/opencode/skills/docker/` | Container-based dev helper |
| `~/.agents/skills/` + `~/.claude/skills/` — `emilkowalski` skills | Motion & interface craft (animate, apple-design, break-ui, mobile-native, review/improve-animations, write-swift…) |
| `~/.agents/skills/skill-inspector/` | NVIDIA SkillSpector — pre-install skill safety review |
| `~/.agents/skills/all-deploy/` + `publish-website/` | Hainrixz deployment suite |
| `~/.config/opencode/skills/token-optimizer/` | Prompt improvement |
| `~/.claude/skills/ui-ux-pro-max/` | Brand, slides, banners, UI styling |
| `Documents/.agents/skills/` | Node.js patterns, accessibility |
| `Documents/.opencode/skills/` | UI/UX Pro Max |

## Pending core additions (documented only, not vendored)

| Skill | Source | GitHub | Purpose |
|-------|--------|--------|---------|
| jev-agent | upstream | https://github.com/jev-ai/jev-agent-skill | Typed decisions (choice / score / yes-no) via Jev AI API; needs `JEV_API_KEY`, sends query content to thejevai.com |

Related repos reviewed 2026-10-14, not vendored: browser-use/jev-ultrafast, tamaratran/fast-jev-compaction, jkudish/jev-mcp, qkal/Canny.
Design/animation repos incorporated into skills/ (MIT, licenses in docs/third-party-licenses/): greensock/gsap-skills (8), AThevon/genjutsu (bunshin, cast, paint, _jutsu), lottiefiles/motion-design-skill (motion-design), zanwei/design-dna (as design-dna-tokens; name collides with the existing design-dna). Not incorporated: CloudAI-X/threejs-skills (no license).
Details and caveats in `docs/CORE-EXECUTION-SUITE.md` (Pillar 10).
