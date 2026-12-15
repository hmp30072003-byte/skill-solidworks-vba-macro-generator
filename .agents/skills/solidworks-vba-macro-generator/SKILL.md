---
name: solidworks-vba-macro-generator
description: "SOLIDWORKS Type-Safe VBA (.swp/.bas) Macro Generator & Linter. Use when the user asks to automate solidworks type-safe vba (.swp/.bas) macro generator & linter, run solidworks cad workflows (SldWorks.SldWorks, IModelDoc2, SelectionMgr), or generate validated engineering outputs (generated_macro.bas, macro_lint_report.json)."
license: MIT
compatibility: "Antigravity, Claude Code, OpenAI Codex (Python 3.10+)"
metadata:
  track: solidworks_cad
  author: hmp30072003-byte
  version: "1.0.0"
---

# SOLIDWORKS Type-Safe VBA (.swp/.bas) Macro Generator & Linter

## Purpose
AI-generated SOLIDWORKS VBA macros often omit Option Explicit, fail 64-bit PtrSafe declarations, or crash on null SelectionMgr returns.

## Engineering Context
Synthesizes guarded SOLIDWORKS VBA macros with Option Explicit, error traps, and null-interface checks, plus static VBA linting.

## Step-by-Step Usage Instructions
1. **Inspect inputs and references**: Read `references/api-cheatsheet.md` and
   `examples/sample-input.json` before invoking the script.
2. **Validate in dry-run / mock mode first**: Run `generate_sw_vba.py` with `--dry-run`
   to verify parameter bounds, schema compliance, and expected output files without
   consuming floating CAE/MATLAB licenses.
3. **Execute live backend (when licensed tool is available)**: Omit `--dry-run` only
   after confirming an active host license and backing up target project files.
4. **Audit outputs**: Inspect generated JSON/CSV artifacts and report pass/fail margins.

## CLI Argument Specifications
Script path: `scripts/generate_sw_vba.py`

| Flag | Description |
| --- | --- |
| `--template` | CLI parameter for `generate_sw_vba.py` |
| `--spec` | CLI parameter for `generate_sw_vba.py` |
| `--dry-run` | CLI parameter for `generate_sw_vba.py` |
| `--output` | CLI parameter for `generate_sw_vba.py` |

Example invocation:
```bash
python .agents/skills/solidworks-vba-macro-generator/scripts/generate_sw_vba.py --input .agents/skills/solidworks-vba-macro-generator/examples/sample-input.json --dry-run --output ./out
```

## Expected Outputs
- `generated_macro.bas`
- `macro_lint_report.json`

## Safety Boundaries
- Always start with `--dry-run` when validating untrusted inputs or running in CI.
- Never overwrite source CAD/FEA/Simulink model files in place; write artifacts to a
  dedicated `--output` directory.
- Reject non-physical parameters (negative loads, zero denominators, inverted
  temperature bounds) before invoking external engine APIs.
- Never embed proprietary license keys, server hostnames, or credentials in outputs.
