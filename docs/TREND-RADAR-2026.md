# Radar de Skills 2026

> Generado el 2026-12-05 desde `skills-catalog.json`.
>
> Cada categoría contiene al menos 15 candidatos priorizados. Son skills ya presentes en el vault, por lo que este documento sirve para revisar calidad, origen y solapamientos antes de ampliar el bundle.

## Cómo leerlo

La prioridad combina señales de MCP, seguridad de supply chain, evaluación/regresión, observabilidad y workflows agénticos. La puntuación no es una certificación de calidad. Para importar una skill externa hay que comprobar `SKILL.md`, licencia, scripts, dependencias y comportamiento.

## Cobertura

| Categoría | Skills actuales | Radar | Estado |
|---|---:|---:|---|
| `AI_AGENTS` | 248 | 15 | OK |
| `BACKEND_API` | 87 | 15 | OK |
| `BUSINESS_STRATEGY` | 71 | 15 | OK |
| `COMPLIANCE_LEGAL` | 54 | 15 | OK |
| `CORE_INVARIANTS` | 25 | 15 | OK |
| `DATA_ANALYTICS` | 50 | 15 | OK |
| `DESIGN_UI` | 335 | 15 | OK |
| `DEVOPS_CLOUD` | 248 | 15 | OK |
| `ENGINEERING_PRACTICES` | 252 | 15 | OK |
| `INTEGRATIONS_AUTOMATION` | 914 | 15 | OK |
| `MARKETING_GROWTH` | 57 | 15 | OK |
| `MOBILE_DESKTOP` | 87 | 15 | OK |
| `OTHER` | 441 | 15 | OK |
| `PERFORMANCE_OBSERVABILITY` | 85 | 15 | OK |
| `PRODUCTIVITY_PEOPLE` | 57 | 15 | OK |
| `PROJECT_MANAGEMENT` | 29 | 15 | OK |
| `SALES_COMMS` | 32 | 15 | OK |
| `SECURITY_OWASP` | 84 | 15 | OK |
| `SEO_CONTENT` | 30 | 15 | OK |
| `TESTING_QA` | 223 | 15 | OK |
| `VIDEO_ANIMATION` | 104 | 15 | OK |
| `WRITING_CONTENT` | 78 | 15 | OK |

## AI_AGENTS

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `oh-my-hermes` | evaluation, agentic | Multi-agent orchestration workflow (Research → Interview → Plan → Execution → Verification). Coordinates speci |
| 2 | `agent-evaluation` | evaluation, agentic | Design and run evidence-based evaluations for AI agents, tool workflows, and multi-step tasks. Use when compar |
| 3 | `agent-observability` | security, observability, agentic | Instrument and audit AI-agent runs with traces, tool-call logs, latency, token, cost, and outcome signals. Use |
| 4 | `create-mcp-eval` | MCP, evaluation | Generates comprehensive evaluation suites for any Model Context Protocol (MCP) server using @mcpjam/sdk. Suppo |
| 5 | `using-n8n-mcp-skills` | MCP, evaluation, agentic | Use when building, editing, validating, testing, or debugging an n8n workflow through the n8n-mcp MCP server — |
| 6 | `agent-skill-stack` | evaluation, agentic | Finds, evaluates, and assembles the smallest compatible set of AI Agent Skills for an end-to-end natural langu |
| 7 | `agent-watchdog` | security, agentic | Audits, reviews, compares, or fixes another agent's work from a Codex session ID, Claude Code session transcri |
| 8 | `AgentDB Vector Search` | evaluation, agentic | Implement semantic vector search with AgentDB for intelligent document retrieval, similarity matching, and con |
| 9 | `agenthub` | agentic | Multi-agent collaboration plugin that spawns N parallel subagents competing on the same task via git worktree  |
| 10 | `agentic-awesome-skills` | agentic | Directorio curado de habilidades avanzadas para agentes autónomos y sistemas multi-agente. |
| 11 | `agentic-engineering` | evaluation, agentic | Operate as an agentic engineer using eval-first execution, task decomposition, and cost-aware model routing. U |
| 12 | `agentic-eval` | evaluation, agentic | Patterns and techniques for evaluating and improving AI agent outputs. Implements self-critique, reflection lo |
| 13 | `agentic-os` | agentic | Build persistent multi-agent operating systems on Claude Code / Antigravity. Covers kernel architecture, speci |
| 14 | `codebase-memory-mcp` | MCP, agentic | Indexes a codebase into a persistent knowledge graph so agents can query callers, callees, type hierarchies, a |
| 15 | `elevenlabs-agents` | agentic | Build conversational AI voice agents with ElevenLabs Platform. Workflow: configure agent, add tools and knowle |

## BACKEND_API

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `springboot-verification` | security, evaluation | Verification loop for Spring Boot projects: build, tests, security. |
| 2 | `voltagent-docs-bundle` | agentic | Look up VoltAgent documentation embedded in node_modules/@voltagent/core/docs for version-matched docs. Use fo |
| 3 | `Codex-api` | MCP, agentic | - Reference for the Codex API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents,  |
| 4 | `django-access-review` | security, observability | Django access control & IDOR security review. Use when applying patterns from getsentry/django-access-review o |
| 5 | `django-perf-review` | observability | Django N+1 query and ORM performance review. Use when applying patterns from getsentry/django-perf-review or w |
| 6 | `database-optimizer` | observability | Optimizes database queries and improves performance across PostgreSQL and MySQL systems. Use when investigatin |
| 7 | `django-tdd` | evaluation | Django testing strategies with pytest-django. Use when applying patterns from affaan-m/django-tdd or when user |
| 8 | `django-verification` | evaluation | Django verification loop & deployment checks. Use when applying patterns from affaan-m/django-verification or  |
| 9 | `document-api-endpoint` | observability | Document & type Sentry API endpoints. Use when applying patterns from getsentry/document-api-endpoint or when  |
| 10 | `fastapi-expert` | observability | Use when building high-performance async Python APIs with FastAPI and Pydantic V2. Invoke to create REST endpo |
| 11 | `ln-643-api-contract-auditor` | security | Checks layer leakage in method signatures, missing DTOs, entity leakage to API, inconsistent error contracts.  |
| 12 | `ring-planning-backend-refactor` | security | Planning a backend refactor: audits an existing Go or TypeScript backend against Ring/Lerian standards and pro |
| 13 | `seo-unlighthouse` | security | Multi-page Lighthouse audit via the MIT-licensed Unlighthouse CLI. Free-tier alternative to running PageSpeed  |
| 14 | `spring-boot-engineer` | security | Generates Spring Boot 3.x configurations, creates REST controllers, implements Spring Security 6 authenticatio |
| 15 | `sql-database-assistant` | observability | Use when the user asks to write SQL queries, optimize database performance, generate migrations, explore datab |

## BUSINESS_STRATEGY

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `blue-ocean-strategy` | evaluation | Create uncontested market space using value innovation instead of competing head-to-head. Use when the user me |
| 2 | `business-investment-advisor` | evaluation | Business investment analysis and capital allocation advisor. Use when evaluating whether to invest in equipmen |
| 3 | `good-strategy-bad-strategy` | security | Formulate and audit real strategy using Richard Rumelt''s "Good Strategy Bad Strategy": an honest diagnosis, a |
| 4 | `lean-analytics` | security | Choose and audit startup metrics using Croll and Yoskovitz''s "Lean Analytics". Use when the user mentions "wh |
| 5 | `search-strategy` | agentic | Query decomposition and multi-source search orchestration. Breaks natural language questions into targeted sea |
| 6 | `ads-budget` | general | Plan and review paid-media budgets, bidding, pacing, marginal return, forecasts, CPA, ROAS, MER, LTV:CAC, cons |
| 7 | `ads-optimize` | general | Diagnose and draft or explicitly apply paid-ad optimizations using evidence, financial constraints, experiment |
| 8 | `aussie-business-english` | general | Australian business English writing style for professional communications. Warm, direct, EN-AU spelling. Use w |
| 9 | `award-application` | general | Write compelling award submissions, grant applications, and competition entries. Maps achievements to selectio |
| 10 | `board-deck-builder` | general | Assembles comprehensive board and investor update decks by pulling perspectives from all C-suite roles. Use wh |
| 11 | `board-prep` | general | Board meeting preparation for the adversarial scenario, not the friendly one. Forces numbers-cold mastery, ant |
| 12 | `boardroom` | general | /cs:boardroom <brief — 6-phase multi-role deliberation across the C-suite with Phase 2 isolation, critic pre-s |
| 13 | `business-case-builder` | general | Build business cases with cost-benefit analysis, ROI calculations, risk assessment, implementation timeline, a |
| 14 | `business-growth-skills` | general | Router/index for the 4 business & growth skills bundled in this plugin: customer-success-manager (health scori |
| 15 | `business-operations-skills` | general | Use when running, diagnosing, or designing internal business operations — process documentation, vendor SLAs,  |

## COMPLIANCE_LEGAL

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `qe-security-compliance` | security | Security auditing, vulnerability scanning, and compliance validation for OWASP, SOC2, GDPR, and other standard |
| 2 | `information-security-manager-iso27001` | security | ISO 27001 ISMS implementation and cybersecurity governance for HealthTech and MedTech companies. Use when desi |
| 3 | `azure-compliance` | security | Run Azure compliance and security audits with azqr plus Key Vault expiration checks. Covers best-practice asse |
| 4 | `qe-iterative-loop` | evaluation | Runs autonomous red-green-refactor loops to fix failing tests, reach coverage targets, and satisfy quality gat |
| 5 | `senior-secops` | security, evaluation | Senior SecOps engineer skill for application security, vulnerability management, compliance verification, and  |
| 6 | `ads-research` | evaluation | Refresh Codex Ads platform, API, policy, regulation, benchmark, issue, pull-request, fork, and repository evid |
| 7 | `apple-hig-expert` | security | Audits and designs iOS/macOS/watchOS/visionOS interfaces against the Apple Human Interface Guidelines, includi |
| 8 | `ciso-advisor` | security | Security leadership for growth-stage companies. Risk quantification in dollars, compliance roadmap (SOC 2/ISO  |
| 9 | `compliance-testing` | evaluation | Regulatory compliance testing for GDPR, CCPA, HIPAA, SOC2, PCI-DSS and industry-specific regulations. Use when |
| 10 | `compliance-tracking` | security | Track compliance requirements and audit readiness. Trigger with "compliance", "audit prep", "SOC 2", "ISO 2700 |
| 11 | `gdpr-audit-prep` | security | /cs:gdpr-audit-prep <scope — GDPR audit 6-question Article-cited forcing interrogation. Use before annual inte |
| 12 | `gdpr-dsgvo-expert` | agentic | GDPR and German DSGVO compliance automation. Scans codebases for privacy risks, generates DPIA documentation,  |
| 13 | `hipaa-compliance` | security | HIPAA privacy & security compliance. Use when applying patterns from affaan-m/hipaa-compliance or when user me |
| 14 | `iso27001-audit-prep` | security | /cs:iso27001-audit-prep <scope — ISO 27001 ISMS audit readiness 6-question forcing interrogation. Use before a |
| 15 | `iso42001-specialist` | security | ISO/IEC 42001:2023 AI Management System (AIMS) specialist for compliance teams running internal audits. Three  |

## CORE_INVARIANTS

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `agent-supply-chain` | security, agentic | Verifies supply chain integrity for AI agent plugins, tools, and dependencies. Generates SHA-256 integrity man |
| 2 | `jev-agent` | agentic | Use the Jev AI decision API from an AI coding agent when a workflow needs a typed choice, score, or yes/no jud |
| 3 | `agent-skill-validator` | agentic | Validates SKILL.md files against the official agentskills.io specification before publishing. Checks YAML fron |
| 4 | `agentmemory` | agentic | Persistent long-term memory for coding agents (rohitg00/agentmemory). Install the local memory server, wire it |
| 5 | `ai-regression-testing` | evaluation | Regression testing strategies for AI-assisted development. Implements sandbox-mode API testing without DB depe |
| 6 | `skill-seekers` | evaluation, agentic | Búsqueda activa, evaluación e ingesta automatizada de nuevas habilidades agenticas desde repositorios remotos. |
| 7 | `archify` | agentic | Turn a codebase or system description into a polished, interactive system map, architecture diagram, workflow, |
| 8 | `memU` | agentic | Install or uninstall memU for whatever agent you are — identify your host, print its packaged guide, and follo |
| 9 | `skill-inspector` | agentic | Review AI agent skills before installation using NVIDIA SkillSpector and source-aware semantic review. Use whe |
| 10 | `skills-cli` | agentic | Install, browse, update and author agent skills with the `skills` CLI (vercel-labs/skills, run via `npx skills |
| 11 | `claude-mem` | agentic | Persistent architectural decisions and session memory across agent invocations. |
| 12 | `verification-before-completion` | evaluation | Verification commands required before claiming completion. |
| 13 | `aprende-skill` | general | Metodología de aprendizaje activo y aprendizaje acelerado para asimilar rápidamente nuevos dominios técnicos. |
| 14 | `caveman` | general | Ultra-compressed communication mode. Cuts token usage ~75% by dropping filler, articles, and pleasantries whil |
| 15 | `context-mode` | general | Gestión ultra-eficiente de la ventana de contexto de sesión, compresión dinámica de tokens y poda de informaci |

## DATA_ANALYTICS

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `ring-creating-grafana-dashboards` | observability | Authoring Grafana dashboards for Go services instrumented with lib-observability telemetry (tracing, metrics,  |
| 2 | `minions` | agentic | Local Kanban task dashboard for agent task orchestration (runs on localhost:6969). Manages In Progress, Review |
| 3 | `qe-test-reporting-analytics` | evaluation | Advanced test reporting, quality dashboards, predictive analytics, trend analysis, and executive reporting for |
| 4 | `test-metrics-dashboard` | evaluation | Use when querying test history, analyzing flakiness rates, tracking MTTR, or building quality trend dashboards |
| 5 | `test-reporting-analytics` | evaluation | Advanced test reporting, quality dashboards, predictive analytics, trend analysis, and executive reporting for |
| 6 | `analytics` | security | When the user wants to set up, improve, or audit analytics tracking and measurement. Also use when the user me |
| 7 | `analytics-tracking` | security | Set up, audit, and debug analytics tracking implementation — GA4, Google Tag Manager, event taxonomy, conversi |
| 8 | `campaign-analytics` | observability | Analyzes campaign performance with multi-touch attribution, funnel conversion analysis, and ROI calculation fo |
| 9 | `data-exploration` | evaluation | Profile and explore datasets to understand their shape, quality, and patterns before analysis. Use when encoun |
| 10 | `data-validation` | evaluation | QA an analysis before sharing with stakeholders — methodology checks, accuracy verification, and bias detectio |
| 11 | `ralph-loop-kiro-specs` | agentic | Automated iterative agent runner for spec-based development in Kiro. Wraps kiro-cli in a self-correcting bash  |
| 12 | `report` | evaluation | Generate test report. Use when user says "test report", "results summary", "test status", "show results", "tes |
| 13 | `spark-engineer` | observability | Use when writing Spark jobs, debugging performance issues, or configuring cluster settings for Apache Spark ap |
| 14 | `statistical-analysis` | evaluation | Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testi |
| 15 | `statistical-analyst` | evaluation | Run hypothesis tests, analyze A/B experiment results, calculate sample sizes, and interpret statistical signif |

## DESIGN_UI

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `agent-designer` | agentic | Use when the user asks to design a multi-agent system, pick an orchestration pattern (supervisor/swarm/pipelin |
| 2 | `agent-workflow-designer` | agentic | Design production-grade multi-agent workflows with clear pattern choice (sequential, parallel, hierarchical),  |
| 3 | `skill-judge` | evaluation, agentic | Evaluate Agent Skill design quality against specification. |
| 4 | `accessibility-testing` | evaluation | WCAG 2.2 compliance testing, screen reader validation, and inclusive design verification. Use when ensuring le |
| 5 | `cro-methodology` | security, evaluation | Audit websites and landing pages for conversion issues and design evidence-based A/B tests. Use when the user  |
| 6 | `loop-library` | security, agentic | Discover, find, compare, audit, repair, adapt, and design repeatable AI-agent loops with explicit triggers, ac |
| 7 | `qe-a11y-ally` | security, evaluation | Comprehensive WCAG accessibility auditing with multi-tool testing (axe-core + pa11y + Lighthouse), TRUE PARALL |
| 8 | `qe-accessibility-testing` | evaluation | WCAG 2.2 compliance testing, screen reader validation, and inclusive design verification. Use when ensuring le |
| 9 | `redesign` | security, evaluation | Upgrade an existing website or app to premium quality without breaking functionality — audit the current desig |
| 10 | `redesign-existing-projects` | security, evaluation | Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, |
| 11 | `ux-heuristics` | security, evaluation | Evaluate and improve interface usability using heuristic analysis. Use when the user mentions "usability audit |
| 12 | `a11y-ally` | security | Use when running comprehensive WCAG accessibility audits with axe-core + pa11y + Lighthouse, generating contex |
| 13 | `a11y-audit` | security | Accessibility audit skill for scanning, fixing, and verifying WCAG 2.2 Level A and AA compliance across React, |
| 14 | `ads-pinterest` | security | Audit Pinterest Ads measurement, Pinterest Tag and Conversions API, catalog and shopping readiness, visual cre |
| 15 | `ads-reddit` | security | Audit Reddit Ads measurement, campaign structure, community and interest targeting, creative-native fit, catal |

## DEVOPS_CLOUD

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `agent-ready-cloudflare` | security, agentic | Audit and improve website readiness for AI agents using the Cloudflare "Is It Agent Ready?" scanner (isitagent |
| 2 | `azure-mgmt-applicationinsights-dotnet` | observability | Azure Application Insights SDK for .NET. Application performance monitoring and observability resource managem |
| 3 | `github-actions` | evaluation, agentic | CI/CD workflow patterns, testing pipelines, deployment automation. Use when setting up GitHub Actions workflow |
| 4 | `qcsd-cicd-swarm` | evaluation | Use when enforcing CI/CD quality gates before release, running regression analysis, detecting flaky tests, or  |
| 5 | `agent-framework-azure-ai-py` | agentic | Build Azure AI Foundry agents using the Microsoft Agent Framework Python SDK (agent-framework-azure-ai). Use w |
| 6 | `azure-ai-agents-persistent-dotnet` | agentic | Azure AI Agents Persistent SDK for .NET. Low-level SDK for creating and managing AI agents with threads, messa |
| 7 | `azure-ai-agents-persistent-java` | agentic | Azure AI Agents Persistent SDK for Java. Low-level SDK for creating and managing AI agents with threads, messa |
| 8 | `all-deploy` | security, agentic | Deploys websites, web apps, APIs, and agents to the internet with a strict pre-deploy audit and a preview → he |
| 9 | `azure-aigateway` | MCP, agentic | Configure Azure API Management as an AI Gateway for AI models, MCP tools, and agents. WHEN: semantic caching,  |
| 10 | `azure-communication-callautomation-java` | agentic | Build call automation workflows with Azure Communication Services Call Automation Java SDK. Use when implement |
| 11 | `cicd-pipeline-qe-orchestrator` | evaluation | Orchestrate quality engineering across CI/CD pipeline phases. Use when designing test strategies, planning qua |
| 12 | `flow-nexus-swarm` | agentic | Cloud-based AI swarm deployment and event-driven workflow automation with Flow Nexus platform |
| 13 | `github-release-management` | evaluation, agentic | Comprehensive GitHub release orchestration with AI swarm coordination for automated versioning, testing, deplo |
| 14 | `qe-cicd-pipeline-qe-orchestrator` | evaluation | Orchestrate quality engineering across CI/CD pipeline phases. Use when designing test strategies, planning qua |
| 15 | `qe-github-release-management` | evaluation, agentic | Comprehensive GitHub release orchestration with AI swarm coordination for automated versioning, testing, deplo |

## ENGINEERING_PRACTICES

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `AgentDB Performance Optimization` | observability, agentic | Optimize AgentDB performance with quantization (4-32x memory reduction), HNSW indexing (150x faster search), c |
| 2 | `audit` | security, evaluation, observability | Run technical quality checks across accessibility, performance, theming, responsive design, and anti-patterns. |
| 3 | `isms-audit-expert` | security, evaluation | Information Security Management System (ISMS) audit expert for ISO 27001 compliance verification, security con |
| 4 | `ln-620-codebase-auditor` | security, evaluation | Coordinates codebase audit across security, build, code quality, dependencies, and architecture. Use when audi |
| 5 | `obra-superpowers-code-review` | security, evaluation, observability | Adversarial code review and quality check covering security, performance, readability, and adherence to requir |
| 6 | `benchmark` | evaluation, observability | Performance regression detection using the browse daemon. (gstack) |
| 7 | `auditoria-fullstack-master` | security | Documento maestro de auditoria y rearquitectura full-stack (v11.5, 34 fases, 45 reglas) - seguridad, secretos, |
| 8 | `dependency-risk-audit` | MCP, security | Audit dependencies, plugins, MCP servers, skills, and lockfiles for provenance, version pinning, permissions,  |
| 9 | `diagnosing-bugs` | evaluation, observability | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or r |
| 10 | `ln-402-task-reviewer` | evaluation | Reviews task implementation for quality, code standards, and test coverage. Use when task is in To Review. Set |
| 11 | `ln-613-code-comments-auditor` | security, evaluation | Checks inline code documentation quality: WHY-not-WHAT, density, forbidden content, docstrings quality, actual |
| 12 | `ln-622-build-auditor` | security, evaluation | Checks compiler/linter errors, deprecation warnings, type errors, failed tests, build config issues. Use when  |
| 13 | `ln-650-persistence-performance-auditor` | security, observability | Coordinates persistence and performance audit across queries, transactions, runtime, and resource lifecycle. U |
| 14 | `ln-653-runtime-performance-auditor` | security, observability | Checks blocking IO in async, unnecessary allocations, sync sleep, string concat in loops, redundant copies. Us |
| 15 | `ring-detecting-goroutine-leaks` | security, evaluation | Detecting goroutine leaks in Go: greps for goroutine patterns, audits goleak coverage (VerifyTestMain/VerifyNo |

## INTEGRATIONS_AUTOMATION

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `agent-mail-automation` | MCP, agentic | Automate Agent Mail tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 2 | `agentql-automation` | MCP, agentic | Automate Agentql tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 3 | `agenty-automation` | MCP, agentic | Automate Agenty tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 4 | `mcp-builder` | MCP, evaluation | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with externa |
| 5 | `realphonevalidation-automation` | MCP, evaluation, agentic | Automate Realphonevalidation tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 6 | `remote-retrieval-automation` | MCP, evaluation, agentic | Automate Remote Retrieval tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 7 | `securitytrails-automation` | MCP, security, agentic | Automate Securitytrails tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 8 | `dmux-workflows` | agentic | Multi-agent tmux pane orchestration. Use when applying patterns from affaan-m/dmux-workflows or when user ment |
| 9 | `agent-browser` | agentic | Browser automation CLI for AI agents. Use when the user needs to interact with websites, including navigating  |
| 10 | `eval-driven-dev` | evaluation, agentic | Evaluation-driven development workflow. Use when applying patterns from github/eval-driven-dev or when user me |
| 11 | `aero-workflow-automation` | MCP, agentic | Automate Aero Workflow tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 12 | `benchmark-email-automation` | MCP, evaluation, agentic | Automate Benchmark Email tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 13 | `doppler-secretops-automation` | MCP, security, agentic | Automate Doppler Secretops tasks via Rube MCP (Composio). Always search tools first for current schemas. |
| 14 | `fillout_forms-automation` | MCP, agentic | Automate Fillout tasks via Rube MCP (Composio): forms, submissions, workflows, and form builder. Always search |
| 15 | `google_search_console-automation` | MCP, observability, agentic | Automate Google Search Console tasks via Rube MCP (Composio): search performance, URL inspection, sitemaps, an |

## MARKETING_GROWTH

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `ads-google` | security, observability | Audit Google Ads measurement, Search, Shopping, Performance Max, Demand Gen, YouTube-linked inventory, keyword |
| 2 | `competitor-signal-audit` | security, agentic | Compare products, repositories, skills, or agent platforms using current public signals, capabilities, adoptio |
| 3 | `social-media-analyzer` | evaluation, observability | Social media campaign analysis and performance tracking. Calculates engagement rates, ROI, and benchmarks acro |
| 4 | `ads-apple` | security | Audit Apple Ads measurement, AdServices and AdAttributionKit, campaign and keyword structure, Search Match, Ap |
| 5 | `ads-attribution` | security | Audit cross-platform attribution, conversion definitions, reporting windows, GA4, AdServices and AdAttribution |
| 6 | `ads-microsoft` | security | Audit Microsoft Advertising measurement, UET, search and audience campaigns, Google imports, syndication, keyw |
| 7 | `aso` | security | When the user wants to audit or optimize an App Store or Google Play listing. Also use when the user mentions  |
| 8 | `feature-flags-architect` | security | Use when adding, retiring, or auditing feature flags. Triggers on "add a flag", "ship behind a flag", "rollout |
| 9 | `launch-experiment` | evaluation | Design and evaluate a product launch experiment across positioning, audience, channel, asset, timing, and meas |
| 10 | `marketplace-readiness` | MCP | Prepare a skill, plugin, MCP server, or developer tool for publication in a marketplace or directory. Use when |
| 11 | `ads-launch` | general | Draft or explicitly apply a paid-ad campaign launch through Codex Ads capability-gated adapters. Use for campa |
| 12 | `brand-voice-enforcement` | general | This skill applies brand guidelines to content creation. It should be used when the user asks to "write an ema |
| 13 | `building-dbt-semantic-layer` | general | Use when creating or modifying dbt Semantic Layer components — semantic models, metrics, dimensions, entities, |
| 14 | `campaign-planner` | general | Plan comprehensive marketing campaigns from strategy through execution. Develop campaign briefs, select optima |
| 15 | `co-marketing` | general | When the user wants to find co-marketing partners, plan joint campaigns, or brainstorm partnership opportuniti |

## MOBILE_DESKTOP

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `responsiveness-check` | evaluation, agentic | Test website responsiveness across viewport widths using browser automation. Resizes a single session through  |
| 2 | `swift-mcp-server-generator` | MCP | Generate complete MCP server project in Swift. |
| 3 | `ads-snapchat` | security | Audit Snapchat Ads measurement, Snap Pixel and Conversions API, mobile and app campaigns, creative, AR and cat |
| 4 | `ads-tiktok` | security | Audit TikTok Ads measurement, Pixel and Events API, mobile-first creative, audiences, Smart+, Shop and commerc |
| 5 | `expo-skill-feedback` | observability | Telemetry & feedback for Expo skills. Use when applying patterns from expo/expo-skill-feedback or when user me |
| 6 | `flutter-add-integration-test` | evaluation | Flutter Driver integration tests. Use when applying patterns from flutter/flutter-add-integration-test or when |
| 7 | `flutter-add-widget-test` | evaluation | Component-level WidgetTester tests. Use when applying patterns from flutter/flutter-add-widget-test or when us |
| 8 | `google-apps-script` | agentic | Build Google Apps Script automation for Sheets and Workspace apps. Produces scripts with custom menus, trigger |
| 9 | `ios-sync` | evaluation | Regenerate the iOS debug bridge against the latest upstream gstack templates. (gstack) |
| 10 | `mobile-testing` | evaluation | Comprehensive mobile testing for iOS and Android platforms including gestures, sensors, permissions, device fr |
| 11 | `qe-mobile-testing` | evaluation | Comprehensive mobile testing for iOS and Android platforms including gestures, sensors, permissions, device fr |
| 12 | `react-native` | observability | React Native and Expo patterns for building performant mobile apps. Covers list performance, animations with R |
| 13 | `Scale Game` | evaluation | Test at extremes (1000x bigger/smaller, instant/year-long) to expose fundamental truths hidden at normal scale |
| 14 | `ios-design-review` | security | Visual design audit for iOS apps on real hardware. (gstack) |
| 15 | `swift-protocol-di-testing` | evaluation | Protocol-based dependency injection for testable Swift. |

## OTHER

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `healthcare-eval-harness` | evaluation | Patient safety evaluation harness. Use when applying patterns from affaan-m/healthcare-eval-harness or when us |
| 2 | `iterative-retrieval` | evaluation | Progressive context retrieval pattern. Use when applying patterns from affaan-m/iterative-retrieval or when us |
| 3 | `obra-superpowers-subagent-driven-development` | agentic | Orchestrates parallel or modular subagent execution loops for multi-task engineering workloads. |
| 4 | `efficient-frontier` | agentic | Frontier model orchestration with subagents. Use when applying patterns from BuilderIO/efficient-frontier or w |
| 5 | `do` | agentic | Execute a phased implementation plan using subagents. Use when asked to execute, run, or carry out a plan — es |
| 6 | `doublecheck` | evaluation | Three-layer verification pipeline for AI output. Use when applying patterns from github/doublecheck or when us |
| 7 | `efficient-fable` | agentic | Orchestrate research & coding with cheap subagents. Use when applying patterns from BuilderIO/efficient-fable  |
| 8 | `email-ops` | evaluation | Mailbox triage & send verification. Use when applying patterns from affaan-m/email-ops or when user mentions " |
| 9 | `external-context` | agentic | Invoke document-specialist subagents. Use when applying patterns from Yeachan-Heo/external-context or when use |
| 10 | `github-release` | security | Prepare and publish GitHub releases. Sanitizes code for public release (secrets scan, personal artifacts, LICE |
| 11 | `ln-645-open-source-replacer` | evaluation | Discovers custom modules replaceable by OSS, evaluates alternatives (stars, license, CVE), generates migration |
| 12 | `ln-733-env-configurator` | security | Configures environment variables and secrets protection. Use when setting up .env files and gitignore rules fo |
| 13 | `obra-superpowers-executing-plans` | evaluation | Systematic plan execution with verification loops and progress tracking across long-running development tasks. |
| 14 | `ponytail-gain` | evaluation | Show ponytail's measured impact as a compact scoreboard: less code, less cost, more speed, from the benchmark  |
| 15 | `raffle-winner-picker` | evaluation | Picks random winners from lists, spreadsheets, or Google Sheets for giveaways, raffles, and contests. Ensures  |

## PERFORMANCE_OBSERVABILITY

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `ln-627-observability-auditor` | security, observability | Checks structured logging, health checks, metrics collection, request tracing, log levels. Use when auditing o |
| 2 | `observability-testing-patterns` | evaluation, observability | Observability and monitoring validation patterns for dashboards, alerting, log aggregation, APM traces, and SL |
| 3 | `qe-observability-testing-patterns` | evaluation, observability | Observability and monitoring validation patterns for dashboards, alerting, log aggregation, APM traces, and SL |
| 4 | `azure-mgmt-arizeaiobservabilityeval-dotnet` | evaluation, observability | Azure Resource Manager SDK for Arize AI Observability and Evaluation (.NET). Use when managing Arize AI organi |
| 5 | `observability-and-instrumentation` | observability | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, |
| 6 | `ring-using-lib-observability` | observability | Using lib-observability v1.1.0, Lerian's OpenTelemetry foundation (lib-commons, lib-systemplane, lib-streaming |
| 7 | `voltagent-best-practices` | agentic | VoltAgent architectural patterns and conventions. Covers agents vs workflows, project layout, memory, servers, |
| 8 | `sentry-setup-ai-monitoring` | observability, agentic | Setup Sentry AI Agent Monitoring in any project. Use when asked to monitor LLM calls, track AI agents, or inst |
| 9 | `ship-gate` | security, evaluation | Pre-production audit that scans a codebase for security, database, deployment, code quality, AI/LLM, dependenc |
| 10 | `google-cloud-networking-observability` | observability | Investigate GCP VPC Flow Logs & NAT. Use when applying patterns from google/google-cloud-networking-observabil |
| 11 | `observability-designer` | observability | Design production-ready observability strategies combining metrics, logs, and traces. Includes SLI/SLO design, |
| 12 | `ring-migrating-to-lib-observability` | observability | Migrating a Lerian Go app off lib-commons observability imports (deprecated shims or removed APIs) to lib-obse |
| 13 | `ads-monitor` | evaluation, observability | Monitor paid-ad account pacing, delivery, performance, creative fatigue, tracking, policy, and data quality ac |
| 14 | `chrome-devtools` | observability, agentic | Browser automation, debugging, and performance analysis using Puppeteer CLI scripts. Use for automating browse |
| 15 | `microsoft-foundry` | evaluation, agentic | Deploy, evaluate, fine-tune, and manage Foundry agents end-to-end with azd: hosted agent scaffold/run/deploy,  |

## PRODUCTIVITY_PEOPLE

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `ai-team-orchestration` | agentic | Bootstrap and run a multi-agent AI development team. Sets up parallel dev/QA agents, sprint management, and ta |
| 2 | `board-meeting` | agentic | Multi-agent board meeting protocol for strategic decisions. Runs a structured 6-phase deliberation: context lo |
| 3 | `teams-app-developer` | evaluation, agentic | Builds, tests, and deploys Microsoft 365 apps and agents for Teams and Copilot. Includes sub-skills for projec |
| 4 | `c-level-skills` | agentic | Index and router for the C-level advisory bundle: 33 skills covering 14 C-suite roles, orchestration, cross-cu |
| 5 | `chief-of-staff` | agentic | C-suite orchestration layer. Routes founder questions to the right advisor role(s), triggers multi-role board  |
| 6 | `interview-kit-builder` | evaluation | TRIGGER THIS when preparing interviews, planning hiring processes, creating interview questions, building eval |
| 7 | `red-team` | security | Use when planning or executing authorized red team engagements, attack path analysis, or offensive security si |
| 8 | `ring-using-dev-team` | agentic | Selecting and dispatching the right Ring developer specialist agent (backend Go/TS, frontend, UI designer/engi |
| 9 | `ring-using-pm-team` | agentic | Routing feature planning through the ring-pm-team pre-dev workflow: choosing the Small Track (4 gates, <2 days |
| 10 | `slack-to-teams` | agentic | Sub-skill of microsoft-365-agents-toolkit. Routed expert system with 100+ micro-expert files for migrating Sla |
| 11 | `weekly-review` | security | Use when someone wants to run a weekly review, close open loops, audit stalled projects and commitments, get t |
| 12 | `performance-review-writer` | observability | Draft performance reviews, self-assessments, and peer reviews. |
| 13 | `team` | agentic | Coordinate N agents on shared task list using Claude native teams. |
| 14 | `team-builder` | agentic | Interactive agent picker for dispatching parallel teams. |
| 15 | `billion-dollar-ai-team` | general | Consejo asesor virtual formado por 6 leyendas de los negocios, el marketing y las ventas (Alex Hormozi, Russel |

## PROJECT_MANAGEMENT

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `github-project-management` | agentic | Comprehensive GitHub project management with swarm-coordinated issue tracking, project board automation, and s |
| 2 | `jira-expert` | agentic | Atlassian Jira expert for creating and managing projects, planning, product discovery, JQL queries, workflows, |
| 3 | `qe-github-project-management` | agentic | Comprehensive GitHub project management with swarm-coordinated issue tracking, project board automation, and s |
| 4 | `ads-plan` | general | Create a professional paid-advertising strategy covering objectives, economics, platform selection, campaign a |
| 5 | `agile-product-owner` | general | Agile product ownership for backlog management and sprint execution. Covers user story writing, acceptance cri |
| 6 | `atlassian-templates` | general | Atlassian Template and Files Creator/Modifier expert for creating, modifying, and managing Jira and Confluence |
| 7 | `brief` | general | /cs:brief <topic — Generate a one-page strategy brief from an office-hours intake. First step in the strategic |
| 8 | `feature-forge` | general | Conducts structured requirements workshops to produce feature specifications, user stories, EARS-format functi |
| 9 | `ln-200-scope-decomposer` | general | Decomposes scope into Epics, Stories, and RICE priorities. Use when user has project scope and wants full Agil |
| 10 | `ln-230-story-prioritizer` | general | RICE-scores Stories with market research and generates prioritization table. Use when Stories need business pr |
| 11 | `ln-911-github-triager` | general | Produces prioritized triage report from open GitHub issues, PRs, and discussions. Use when reviewing community |
| 12 | `ln-914-community-responder` | general | Responds to unanswered GitHub discussions and issues with codebase-informed replies. Use when clearing communi |
| 13 | `oh-my-issues` | general | Cluster a GitHub issue backlog by root cause into a small set of plan-master issues, redirect children with a  |
| 14 | `planning-and-task-breakdown` | general | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into imp |
| 15 | `post-mortem` | general | /cs:post-mortem <decision — Honest retrospective on an executed decision, scored against original assumptions  |

## SALES_COMMS

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `vendor-evaluation` | evaluation | Evaluate vendors with comparison matrices, TCO analysis, risk assessment, reference check templates, and negot |
| 2 | `scholar-evaluation` | evaluation | Structured evaluation for scholarly papers and research proposals. |
| 3 | `compensation-benchmarking` | evaluation | TRIGGER THIS when researching market salaries, building compensation strategies, creating salary bands, analyz |
| 4 | `account-research` | general | Research a company or person and get actionable sales intel. Works standalone with web search, supercharged wh |
| 5 | `call-prep` | general | Prepare for a sales call with account context, attendee research, and suggested agenda. Works standalone with  |
| 6 | `call-prep-common-room` | general | Prepare for a customer or prospect call using Common Room signals. Triggers on 'prep me for my call with [comp |
| 7 | `channel-economics` | general | Use when reviewing or rebalancing direct vs. partner-led channel economics — computing fully-loaded cost-to-se |
| 8 | `cold-email` | general | When the user wants to write, improve, or build a sequence of B2B cold outreach emails to prospects who haven' |
| 9 | `commercial-forecaster` | general | Use when building a quarterly bookings forecast, ARR projection, pipeline forecast, NRR projection, or commit/ |
| 10 | `competitive-intel` | general | Systematic competitor tracking that feeds CMO positioning, CRO battlecards, and CPO roadmap decisions. Use whe |
| 11 | `compose-outreach` | general | Generate personalized outreach messages using Common Room signals. Triggers on 'draft outreach to [person]', ' |
| 12 | `contract-and-proposal-writer` | general | Generate professional, jurisdiction-aware business documents: freelance contracts, project proposals, SOWs, ND |
| 13 | `customer-success-manager` | general | Monitors customer health, predicts churn risk, and identifies expansion opportunities using weighted scoring m |
| 14 | `daily-briefing` | general | Start your day with a prioritized sales briefing. Works standalone when you tell me your meetings and prioriti |
| 15 | `draft-outreach` | general | Research a prospect then draft personalized outreach. Uses web research by default, supercharged with enrichme |

## SECURITY_OWASP

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `agent-threat-model` | MCP, security, agentic | Threat-model an AI agent, skill, MCP integration, or tool-using workflow. Use when mapping trust boundaries, p |
| 2 | `gha-security-review` | security, observability, agentic | GitHub Actions workflow security audit. Use when applying patterns from getsentry/gha-security-review or when  |
| 3 | `mcp-security-review` | MCP, security | Audit an MCP server or tool catalog for excessive permissions, unsafe transport, input validation gaps, secret |
| 4 | `qe-security-testing` | security, evaluation | Test for security vulnerabilities using OWASP principles. Use when conducting security audits, testing auth, o |
| 5 | `security-pen-testing` | security, evaluation | Use when the user asks to perform security audits, penetration testing, vulnerability scanning, OWASP Top 10 c |
| 6 | `skill-security-auditor` | security, evaluation, agentic | Security audit and vulnerability scanner for AI agent skills before installation. Use when: (1) evaluating a s |
| 7 | `api-security-testing` | security, evaluation, agentic | Security-test a REST, GraphQL, or gRPC API with Strix — autonomous agents that enumerate endpoints from an Ope |
| 8 | `ln-621-security-auditor` | security | Checks hardcoded secrets, SQL injection, XSS, insecure deps, input validation. Use when auditing security. |
| 9 | `qe-security-visual-testing` | security, evaluation | Security-first visual testing combining URL validation, PII detection, and visual regression with parallel vie |
| 10 | `security-specialist` | security | Runs security audits on codebases — full scans, diff reviews, threat models, vulnerability triage, remediation |
| 11 | `security-testing` | security, evaluation | Scans for security vulnerabilities including XSS, SQL injection, CSRF, and auth flaws using OWASP Top 10 metho |
| 12 | `security-visual-testing` | security, evaluation | Security-first visual testing combining URL validation, PII detection, and visual regression with parallel vie |
| 13 | `security-watch` | security, evaluation | Use when working on security-sensitive code to catch secrets, eval(), innerHTML, and other dangerous patterns  |
| 14 | `skill-security-review` | security, agentic | Review an Agent Skill package for prompt injection, tool poisoning, unsafe scripts, secret handling, persisten |
| 15 | `application-security-testing` | security, evaluation | Application security testing (AppSec) across a whole product with Strix — decide which asset needs which test  |

## SEO_CONTENT

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `agent-ready-sitemap` | agentic | Sub-skill de agent-ready-cloudflare: Implement sitemap.xml |
| 2 | `directory-submissions` | MCP, agentic | When the user wants to submit their product to startup, SaaS, AI, agent, MCP, no-code, or review directories f |
| 3 | `seo-technical` | security | Technical SEO audit across 9 categories: crawlability, indexability, security, URL structure, mobile, Core Web |
| 4 | `schema-markup` | security | When the user wants to implement, audit, or validate structured data (schema markup) on their website. Use whe |
| 5 | `seo` | security | Comprehensive SEO analysis for any website or business type. Full site audits, single-page analysis, technical |
| 6 | `seo-audit` | security | When the user wants to audit, review, or diagnose SEO issues on their site. Also use when the user mentions "S |
| 7 | `seo-dataforseo` | MCP | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), |
| 8 | `seo-images` | observability | Image optimization analysis for SEO and performance. Checks alt text, file sizes, formats, responsive images,  |
| 9 | `backlink-analyzer` | general | Analyze backlinks: link authority, toxic links, building opportunities, competitor gaps. "Who links to me" / " |
| 10 | `cannibalization` | general | Detect keyword cannibalization across your site using GSC data and SERP analysis. Scores severity, recommends  |
| 11 | `claude-seo` | general | SEO técnico, Schema org markup, GEO (Generative Engine Optimization) y optimización de motores de búsqueda de  |
| 12 | `competitor-analysis` | general | Analyze competitor SEO/GEO: keywords, content, backlinks, AI citations, traffic share. "Why do they outrank me |
| 13 | `meta-optimizer` | general | Optimize title tags and meta descriptions for CTR and rankings. Analyzes current meta tags, generates SERP pre |
| 14 | `rank-tracker` | general | Track keyword rankings and SERP changes in traditional search and AI responses over time. "How am I ranking" / |
| 15 | `schema` | general | When the user wants to add, fix, or optimize schema markup and structured data on their site. Also use when th |

## TESTING_QA

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `agentic-quality-engineering` | evaluation, agentic | Use when orchestrating QE agents, understanding PACTS principles, configuring the AQE v3 fleet, or leveraging  |
| 2 | `detection-engineering-coverage-evaluation` | evaluation, agentic | Google SecOps detection engineering workflow. Use when applying patterns from google/detection-engineering-cov |
| 3 | `eval-harness` | evaluation | Formal eval harness for session quality. Use when applying patterns from affaan-m/eval-harness or when user me |
| 4 | `qe-agentic-quality-engineering` | evaluation, agentic | AI agents as force multipliers for quality work. Core skill for all 19 QE agents using PACTS principles. |
| 5 | `ring-testing-skills-with-subagents` | evaluation, agentic | Hardening a skill so it resists rationalization under pressure: run combined-pressure scenarios on a subagent  |
| 6 | `self-eval` | evaluation | Honestly evaluate AI work quality using a two-axis scoring system. Use after completing a task, code review, o |
| 7 | `ln-510-quality-coordinator` | evaluation, agentic | Coordinates code quality checks: metrics, cleanup, agent review, regression, log analysis. Use when Story need |
| 8 | `ln-630-test-auditor` | security, evaluation | Coordinates test suite audit across business logic, E2E coverage, value, isolation, manual quality, and struct |
| 9 | `ln-632-test-e2e-priority-auditor` | security, evaluation | Validates E2E coverage for critical paths (money, security, data integrity). Risk-based prioritization. Use wh |
| 10 | `ln-634-test-coverage-auditor` | security, evaluation | Identifies missing tests for critical paths (money, security, data integrity, core flows). Use when auditing t |
| 11 | `qe-quality-assessment` | evaluation | Evaluates code quality through complexity analysis, lint results, code smell detection, and test health metric |
| 12 | `release-readiness` | security, evaluation, observability | Run a risk-based release gate across requirements, tests, security, migrations, observability, documentation,  |
| 13 | `swarm-advanced` | evaluation, agentic | Advanced swarm orchestration patterns for research, development, testing, and complex distributed workflows |
| 14 | `ads-test` | evaluation | Design and evaluate paid-ad experiments with hypotheses, randomization units, sample-size and duration assumpt |
| 15 | `browser-testing-with-devtools` | MCP, evaluation | Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser |

## VIDEO_ANIMATION

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `slop-eval` | evaluation | Objectively evaluate a UI/web design against the pols.dev anti-slop design law: detect catalogued slop tells w |
| 2 | `fixing-motion-performance` | security, observability | Audit and fix animation performance issues including layout thrashing, compositor properties, scroll-linked mo |
| 3 | `qe-six-thinking-hats` | evaluation | Apply Edward de Bono's Six Thinking Hats methodology to software testing for comprehensive quality analysis. U |
| 4 | `six-thinking-hats` | evaluation | Apply Edward de Bono's Six Thinking Hats methodology to software testing for comprehensive quality analysis. U |
| 5 | `skill-tester` | evaluation | Validate, test, and score the quality of skills within the Codex-skills ecosystem. Comprehensive meta-skill: s |
| 6 | `ads-creative` | security | Audit paid-ad copy, images, video, hooks, concepts, format coverage, platform-native fit, message match, creat |
| 7 | `ads-youtube` | security | Audit YouTube Ads campaign setup, video and Demand Gen inventory, Shorts, in-stream, CTV, creative, audiences, |
| 8 | `critique` | evaluation | Evaluate design from a UX perspective, assessing visual hierarchy, information architecture, emotional resonan |
| 9 | `game-developer` | observability | Use when building game systems, implementing Unity/Unreal Engine features, or optimizing game performance. Inv |
| 10 | `general-video` | agentic | Author or edit a custom HyperFrames composition when no specialized workflow fits, or when BRIEF.md sets flow: |
| 11 | `gsap-performance` | observability | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use wh |
| 12 | `media-use` | agentic | Agent Media OS for a HyperFrames project. Resolve BGM, SFX, image, icon, brand logo, voice, color grade, or LU |
| 13 | `openmontage` | agentic | Autonomous video production team skill for AI agents. Converts script & asset inputs into assembled video cuts |
| 14 | `optimize` | observability | Diagnoses and fixes UI performance across loading speed, rendering, animations, images, and bundle size. Use w |
| 15 | `youtube-downloader` | evaluation | Download YouTube videos with customizable quality and format options. Use this skill when the user asks to dow |

## WRITING_CONTENT

| # | Skill | Señales | Descripción |
|---:|---|---|---|
| 1 | `technical-documentation` | evaluation, agentic | Build and review high-quality technical docs as well as agent instruction files in your repository. |
| 2 | `changelog-generator` | security | Produce consistent, auditable release notes from Conventional Commits. Separates commit parsing, semantic-bump |
| 3 | `content-research-writer` | evaluation | Assists in writing high-quality content by conducting research, adding citations, improving hooks, iterating o |
| 4 | `ln-612-semantic-content-auditor` | security | Checks document semantic content against SCOPE and project goals, coverage gaps, off-topic content, SSOT. Use  |
| 5 | `maintaining-dbt-documentation` | security | Audits dbt documentation coverage and drafts missing model/column descriptions in the project's own house styl |
| 6 | `obra-superpowers-writing-plans` | agentic | Generates implementation plans designed for systematic subagent execution, stressing TDD, YAGNI, and DRY. |
| 7 | `ring-writing-skills` | agentic | Writing or editing a Ring skill: SKILL.md structure, frontmatter and Agent-Search-Optimization rules, token-ef |
| 8 | `seo-content` | evaluation | Content quality and E-E-A-T analysis with AI citation readiness assessment. Use when user says "content qualit |
| 9 | `shopify-content` | agentic | Create and manage Shopify pages, blog posts, navigation, and SEO metadata. Workflow: determine content type, g |
| 10 | `wordpress-content` | agentic | Create and manage WordPress posts, pages, media, categories, and menus. Workflow: determine content type, choo |
| 11 | `writing-skills` | agentic | Creating, editing, and verifying AI agent skills. |
| 12 | `baoyu-url-to-markdown` | general | Fetches any public URL and converts content to clean markdown using site-specific adapters (X/Twitter, YouTube |
| 13 | `codebase-onboarding` | general | Analyze a codebase and generate onboarding documentation for engineers, tech leads, and contractors. Fast fact |
| 14 | `content-brief` | general | Generate a comprehensive SEO content brief from a target keyword. Analyzes SERPs, extracts structure patterns, |
| 15 | `content-creator` | general | Deprecated redirect skill that routes legacy 'content creator' requests to the correct specialist. Use when a  |
