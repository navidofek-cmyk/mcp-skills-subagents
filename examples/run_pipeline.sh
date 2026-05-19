#!/usr/bin/env bash
# Demonstrates the full agent pipeline on the todo_api.py example file.
# Run: bash examples/run_pipeline.sh

set -e
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_ROOT"

echo "============================================"
echo " Claude Code Agent — Demo Pipeline"
echo "============================================"

# 1. Install Python deps
echo ""
echo ">>> [1/4] Installing dependencies..."
pip3 install fastapi httpx pytest --quiet 2>/dev/null || true

# 2. Run MCP filesystem demo
echo ""
echo ">>> [2/4] MCP Filesystem Server demo..."
python3 examples/mcp_filesystem_demo.py

# 3. Run generated tests (if they exist)
echo ""
echo ">>> [3/4] Running tests..."
if [ -d "tests" ]; then
    python3 -m pytest tests/ -v --tb=short 2>&1 | tail -20
else
    echo "No tests yet — use /generate-tests examples/todo_api.py to create them"
fi

# 4. Show available skills
echo ""
echo ">>> [4/4] Available Claude Code skills (/commands):"
for f in .claude/commands/*.md; do
    name=$(basename "$f" .md)
    desc=$(grep -m1 "^#" "$f" | sed 's/# //')
    printf "  %-20s %s\n" "/$name" "$desc"
done

echo ""
echo "============================================"
echo " To use skills, open Claude Code and type:"
echo "   /code-review examples/todo_api.py"
echo "   /generate-tests examples/todo_api.py"
echo "   /explain-code examples/todo_api.py"
echo "   /scaffold FastAPI app with auth"
echo "============================================"
