# Agent Setup Guide

## Co je Claude Code Agent?

Claude Code je AI kódovací agent od Anthropic, který běží v terminálu. Kombinuje velký jazykový model s přímým přístupem k souborovému systému, shellu a externím nástrojům přes MCP.

## 1. MCP Servery (Model Context Protocol)

MCP je open protokol, který umožňuje agentovi komunikovat s externími nástroji a daty přes standardní rozhraní (JSON-RPC přes stdio nebo HTTP).

### Konfigurace (`.claude/settings.json`)

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/cesta/k/projektu"]
    },
    "fetch": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-fetch"]
    },
    "git": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-git", "--repository", "."]
    },
    "sequential-thinking": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
    }
  }
}
```

### Přehled serverů

| Server | Co umí | Kdy použít |
|--------|--------|------------|
| `filesystem` | Čte/píše soubory mimo sandbox | Velké soubory, binárky, přístup mimo projekt |
| `fetch` | Stahuje webové stránky jako Markdown | Dokumentace, API docs, research |
| `git` | `git log`, `diff`, `blame`, `status` | Kontext změn bez opuštění chatu |
| `sequential-thinking` | Strukturované krokovité uvažování | Architektonická rozhodnutí, debugging |

---

## 2. Skills (Vlastní příkazy)

Skills jsou Markdown soubory v `.claude/commands/`. Claude Code je načte jako slash příkazy (`/nazev`).

### Jak napsat skill

```markdown
# /nazev-prikazu

Krátký popis.

## Usage
/nazev-prikazu [argumenty]

## Instructions
Instrukce pro agenta v přirozeném jazyce...
```

### Dostupné skills v tomto projektu

| Příkaz | Popis |
|--------|-------|
| `/code-review [soubor]` | Code review: bezpečnost, výkon, čitelnost |
| `/generate-tests [soubor]` | Generuje pytest testy pro daný soubor |
| `/explain-code [soubor]` | Vysvětlí kód s ASCII diagramem |
| `/refactor [soubor] -- [cíl]` | Refaktoruje bez změny chování |
| `/scaffold [popis]` | Vytvoří scaffold projektu z popisu |

---

## 3. Subagenti

Subagenti jsou specializované instance agenta spouštěné pomocí `Agent()` tool callu z hlavního agenta.

### Workflow s subagenty

```
Uživatel → Hlavní agent
               ├── spawn: Researcher (výzkum, analýza)
               ├── spawn: Coder     (implementace)
               └── spawn: Reviewer  (audit kódu)
```

### Paralelní spouštění

Claude Code může spustit více subagentů najednou (v jediné odpovědi):

```python
# Hlavní agent spustí Coder a Reviewer paralelně
Agent(description="Implement feature X", subagent_type="claude", ...)
Agent(description="Review feature X spec", subagent_type="claude", ...)
```

### Role subagentů v tomto projektu

| Subagent | Soubor | Účel |
|----------|--------|------|
| Researcher | `subagents/researcher.md` | Sběr dat, analýza, specifikace |
| Coder | `subagents/coder.md` | Implementace přesné specifikace |
| Reviewer | `subagents/reviewer.md` | Audit, bezpečnost, testy |

---

## 4. Hooks (automatické akce)

Hooks jsou shell příkazy spouštěné při událostech agenta:

```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Bash",
      "hooks": [{"type": "command", "command": "echo 'Bash použit' >> log.txt"}]
    }],
    "Stop": [{
      "hooks": [{"type": "command", "command": "notify-send 'Claude skončil'"}]
    }]
  }
}
```

---

## 5. Spuštění dema

```bash
# Clone / rozbal projekt
cd hw_02_vibe_coding

# Spusť pipeline demo
bash examples/run_pipeline.sh

# Spusť subagent workflow (vyžaduje ANTHROPIC_API_KEY)
export ANTHROPIC_API_KEY=your_key
python3 examples/subagent_workflow.py

# Použij skill uvnitř Claude Code
claude
> /code-review examples/todo_api.py
> /generate-tests examples/todo_api.py
```
