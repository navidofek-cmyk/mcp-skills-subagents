# Claude Code Agent Configuration — hw_02_vibe_coding

## Project Overview

This project demonstrates a production-ready Claude Code agent setup for software engineering workflows. It includes:

- **MCP Servers**: filesystem, fetch, git, sequential-thinking
- **Custom Skills**: code-review, generate-tests, explain-code, refactor, scaffold
- **Subagents**: researcher, coder, reviewer — for parallel multi-agent workflows

## Architecture

```
hw_02_vibe_coding/
├── .claude/
│   ├── settings.json        # MCP servers, permissions, hooks
│   └── commands/            # Custom slash commands (skills)
│       ├── code-review.md
│       ├── generate-tests.md
│       ├── explain-code.md
│       ├── refactor.md
│       └── scaffold.md
├── subagents/               # Subagent role definitions
│   ├── researcher.md
│   ├── coder.md
│   └── reviewer.md
├── examples/                # Working demo scripts
│   ├── mcp_filesystem_demo.py
│   ├── subagent_workflow.py
│   └── run_pipeline.sh
└── docs/
    └── agent_setup_guide.md
```

## MCP Servers Configured

| Server | Purpose |
|--------|---------|
| `filesystem` | Read/write project files without leaving the chat |
| `fetch` | Fetch documentation, APIs, web content as Markdown |
| `git` | Query git log, diff, blame inline |
| `sequential-thinking` | Structured multi-step reasoning |

## Quick Start

```bash
# Install MCP server dependencies
npx -y @modelcontextprotocol/server-filesystem --help
npx -y @modelcontextprotocol/server-fetch --help

# Run the pipeline demo
bash examples/run_pipeline.sh

# Use a custom skill inside Claude Code
# /code-review src/main.py
# /generate-tests src/utils.py
# /scaffold FastAPI REST API with auth
```

## Coding Conventions

- Python: PEP 8, type hints, no print statements in library code
- Tests: pytest, one test file per source file
- No commented-out code
- Git commits: imperative mood, < 72 chars subject line
