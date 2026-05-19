# hw_02 — Nastavení kódovacího Agenta

Konfigurace Claude Code agenta s MCP servery, vlastními Skills a Subagenty.

## Obsah

```
.claude/
  settings.json          # MCP servery, oprávnění, hooks
  commands/
    code-review.md       # /code-review  — automatický code review
    generate-tests.md    # /generate-tests — generování testů
    explain-code.md      # /explain-code  — vysvětlení kódu
    refactor.md          # /refactor      — refaktorování
    scaffold.md          # /scaffold      — scaffold z popisu

subagents/
  researcher.md          # role: výzkum a specifikace
  coder.md               # role: implementace
  reviewer.md            # role: audit kódu

examples/
  todo_api.py            # ukázkový FastAPI projekt (demo target)
  subagent_workflow.py   # multi-subagent pipeline (Anthropic SDK)
  mcp_filesystem_demo.py # přímé volání MCP filesystem serveru
  run_pipeline.sh        # spustí celé demo

docs/
  agent_setup_guide.md   # kompletní průvodce nastavením
```

## Rychlý start

```bash
bash examples/run_pipeline.sh
```

## Použité technologie

- **Claude Code** — kódovací agent (Anthropic)
- **MCP** — filesystem, fetch, git, sequential-thinking
- **FastAPI** — ukázkový projekt pro demonstraci skills
- **pytest** — testování generované skillami
- **Anthropic Python SDK** — subagent workflow

## Ukázkový projekt postavený agentem

> **DroneBrno** — meetup platforma pro dronové nadšence, postavená živě tímto agentem:
> [github.com/navidofek-cmyk/drone-meetup](https://github.com/navidofek-cmyk/drone-meetup)

Agent autonomně analyzoval web nepyvo.cz, navrhl architekturu, implementoval FastAPI backend + React frontend, přidal Docker Compose a nasadil na lokální síť — bez manuálních zásahů.

## Dokumentace

Viz [docs/agent_setup_guide.md](docs/agent_setup_guide.md) pro úplný přehled konfigurace.
