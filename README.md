# SOLIDWORKS Type-Safe VBA (.swp/.bas) Macro Generator & Linter

An Open Agent Skills (`agentskills.io`) compliant engineering automation skill for
**SOLIDWORKS CAD** workflows, compatible with **Google Antigravity**, **Claude Code**,
and **OpenAI Codex**.

## Problem Statement
AI-generated SOLIDWORKS VBA macros often omit Option Explicit, fail 64-bit PtrSafe declarations, or crash on null SelectionMgr returns.

## Engineering Context
Synthesizes guarded SOLIDWORKS VBA macros with Option Explicit, error traps, and null-interface checks, plus static VBA linting.

Key integrated APIs and concepts:
- `SldWorks.SldWorks`
- `IModelDoc2`
- `SelectionMgr`

## Architecture

```mermaid
flowchart LR
    U[Engineer / Coding Agent] -->|Prompt triggers SKILL.md| S[".agents/skills/solidworks-vba-macro-generator/SKILL.md"]
    S -->|CLI + JSON/Args| P["scripts/generate_sw_vba.py"]
    P -->|--dry-run| M["Deterministic Python Physics / Mock Kernel"]
    P -->|live mode| E["Vendor API (SldWorks.SldWorks, IModelDoc2)"]
    M --> O["Structured Artifacts (generated_macro.bas, macro_lint_report.json)"]
    E --> O
    O --> T["pytest CI Verification"]
```

## Quick Install

### Google Antigravity
Copy `.agents/skills/solidworks-vba-macro-generator` into your project `.agents/skills/` or global
`~/.gemini/antigravity/skills/` directory:
```bash
cp -r .agents/skills/solidworks-vba-macro-generator ~/.gemini/antigravity/skills/solidworks-vba-macro-generator
```

### Claude Code
Copy the skill folder into your repository's `.claude/skills/` or user
`~/.claude/skills/` directory:
```bash
mkdir -p .claude/skills && cp -r .agents/skills/solidworks-vba-macro-generator .claude/skills/solidworks-vba-macro-generator
```

### OpenAI Codex
Codex natively discovers `.agents/skills/<skill-name>/SKILL.md` at the repository
root or under `$CODEX_HOME/skills/`:
```bash
mkdir -p ~/.codex/skills && cp -r .agents/skills/solidworks-vba-macro-generator ~/.codex/skills/solidworks-vba-macro-generator
```

## Usage Example

```bash
python .agents/skills/solidworks-vba-macro-generator/scripts/generate_sw_vba.py --input .agents/skills/solidworks-vba-macro-generator/examples/sample-input.json --dry-run --output ./out
```

Run the license-free CI test suite:
```bash
pytest -v
```

## Repository Structure
- `.agents/skills/solidworks-vba-macro-generator/SKILL.md` — Open Agent Skills specification and safety boundaries
- `.agents/skills/solidworks-vba-macro-generator/scripts/generate_sw_vba.py` — Parameterized Python CLI with `--dry-run`
- `.agents/skills/solidworks-vba-macro-generator/references/api-cheatsheet.md` — API & parameter reference table
- `.agents/skills/solidworks-vba-macro-generator/examples/` — Sample inputs, outputs, and prompt walkthrough
- `tests/` — `pytest` unit test suite running without proprietary licenses
- `.github/workflows/ci.yml` — Automated linting, `SKILL.md` schema check, and `pytest` CI

## License
MIT License — see [LICENSE](LICENSE).
