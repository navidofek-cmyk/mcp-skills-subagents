"""
Demonstrates a multi-subagent workflow using the Claude API (Anthropic SDK).

Workflow:
  1. Researcher subagent  — gathers context about the task
  2. Coder subagent       — implements the feature in parallel with Reviewer
  3. Reviewer subagent    — audits the implementation

Run: python3 examples/subagent_workflow.py
"""
import anthropic
import json

client = anthropic.Anthropic()

RESEARCHER_SYSTEM = """You are a Research subagent. Your job is to analyse a task and produce a
concise specification for a Coder subagent. Return JSON with keys:
  "spec"        : implementation specification (string)
  "test_cases"  : list of test case descriptions (list of strings)
  "warnings"    : potential pitfalls (list of strings)
No prose outside the JSON block."""

CODER_SYSTEM = """You are a Coder subagent. You receive a JSON spec from a Researcher and must
produce working Python code that fulfils it. Return JSON with keys:
  "filename" : target filename
  "code"     : complete file contents
  "notes"    : brief implementation notes
No prose outside the JSON block."""

REVIEWER_SYSTEM = """You are a Reviewer subagent. Review Python code and return JSON with keys:
  "verdict"  : one of APPROVED | APPROVED_WITH_COMMENTS | REJECTED
  "issues"   : list of issue strings (empty if APPROVED)
  "score"    : quality score 1-10
No prose outside the JSON block."""


def run_subagent(system: str, user_message: str, label: str) -> dict:
    print(f"\n>>> Launching {label} subagent...")
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        system=system,
        messages=[{"role": "user", "content": user_message}],
    )
    raw = response.content[0].text.strip()
    # Strip markdown code fence if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    return json.loads(raw)


def run_pipeline(task: str) -> None:
    print(f"=== Multi-Subagent Pipeline ===")
    print(f"Task: {task}\n")

    # Step 1: Researcher
    research = run_subagent(
        RESEARCHER_SYSTEM,
        f"Analyse this task and produce a spec:\n{task}",
        "Researcher",
    )
    print(f"Researcher spec: {research['spec'][:120]}...")

    # Step 2: Coder (uses researcher output)
    code_result = run_subagent(
        CODER_SYSTEM,
        f"Implement this spec:\n{json.dumps(research)}",
        "Coder",
    )
    print(f"Coder produced: {code_result['filename']} ({len(code_result['code'])} chars)")

    # Step 3: Reviewer (audits coder output)
    review = run_subagent(
        REVIEWER_SYSTEM,
        f"Review this code:\n```python\n{code_result['code']}\n```\nOriginal spec: {research['spec']}",
        "Reviewer",
    )
    print(f"\nReview verdict : {review['verdict']} (score: {review['score']}/10)")
    if review["issues"]:
        for issue in review["issues"]:
            print(f"  - {issue}")
    else:
        print("  No issues found.")

    print("\n=== Pipeline complete ===")
    return {"research": research, "code": code_result, "review": review}


if __name__ == "__main__":
    run_pipeline(
        "Write a Python function that validates an email address using a regex "
        "and raises ValueError with a clear message if invalid."
    )
