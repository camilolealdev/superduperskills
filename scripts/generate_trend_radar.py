#!/usr/bin/env python3
"""Generate a reproducible 2026 trend radar from the bundled catalog.

The radar intentionally selects existing bundled skills first. It is a review
queue, not an automatic installer: provenance, license, and runtime needs must
be checked before importing anything from an external repository.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "skills-catalog.json"
OUTPUT = ROOT / "docs" / "TREND-RADAR-2026.md"
LIMIT = 15

TREND_TERMS = {
    "MCP": ("mcp", "model context protocol", "tool contract"),
    "security": ("security", "threat", "supply chain", "secret", "owasp", "audit"),
    "evaluation": ("regression", "eval", "verification", "quality", "benchmark", "test"),
    "observability": ("observability", "telemetry", "sentry", "tracing", "monitoring", "performance"),
    "agentic": ("agent", "workflow", "orchestration", "multi-agent", "automation"),
}

def score(name: str, description: str) -> int:
    text = f"{name} {description}".lower()
    value = 0
    for terms in TREND_TERMS.values():
        value += sum(2 for term in terms if term in text)
    value += 3 if any(x in name.lower() for x in ("mcp", "agent", "eval", "security", "observability")) else 0
    value += 1 if len(description) > 80 else 0
    return value

def main() -> None:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    groups: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for name, value in data.items():
        if not isinstance(value, list) or len(value) < 2:
            continue
        category, description = str(value[0]), str(value[1])
        groups[category].append((name, description))

    lines = [
        "# Radar de Skills 2026",
        "",
        f"> Generado el {date.today().isoformat()} desde `skills-catalog.json`.",
        ">",
        "> Cada categoría contiene al menos 15 candidatos priorizados. Son skills ya presentes en el vault, por lo que este documento sirve para revisar calidad, origen y solapamientos antes de ampliar el bundle.",
        "",
        "## Cómo leerlo",
        "",
        "La prioridad combina señales de MCP, seguridad de supply chain, evaluación/regresión, observabilidad y workflows agénticos. La puntuación no es una certificación de calidad. Para importar una skill externa hay que comprobar `SKILL.md`, licencia, scripts, dependencias y comportamiento.",
        "",
        "## Cobertura",
        "",
        "| Categoría | Skills actuales | Radar | Estado |",
        "|---|---:|---:|---|",
    ]
    for category in sorted(groups):
        lines.append(f"| `{category}` | {len(groups[category])} | {min(LIMIT, len(groups[category]))} | {'OK' if len(groups[category]) >= LIMIT else 'Requiere adquisición'} |")

    for category in sorted(groups):
        candidates = sorted(groups[category], key=lambda item: (-score(*item), item[0].lower()))[:LIMIT]
        lines += ["", f"## {category}", "", "| # | Skill | Señales | Descripción |", "|---:|---|---|---|"]
        for index, (name, description) in enumerate(candidates, 1):
            text = f"{name} {description}".lower()
            signals = [label for label, terms in TREND_TERMS.items() if any(term in text for term in terms)]
            safe_desc = re.sub(r"\s+", " ", description).replace("|", "\\|")[:180]
            lines.append(f"| {index} | `{name}` | {', '.join(signals) or 'general'} | {safe_desc} |")

    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} ({len(groups)} categories, {sum(min(LIMIT, len(v)) for v in groups.values())} radar entries)")

if __name__ == "__main__":
    main()
