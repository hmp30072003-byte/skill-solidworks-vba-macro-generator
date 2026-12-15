# Prompt Walkthrough: SOLIDWORKS Type-Safe VBA (.swp/.bas) Macro Generator & Linter

## Example User Prompt
> "Use `solidworks-vba-macro-generator` to validate baseline parameters in dry-run mode, inspect
> the margins, and summarize whether the design gate passes."

## Agent Execution Flow
1. Agent triggers `solidworks-vba-macro-generator` based on `SKILL.md` description match.
2. Agent executes:
   ```bash
   python .agents/skills/solidworks-vba-macro-generator/scripts/generate_sw_vba.py --input .agents/skills/solidworks-vba-macro-generator/examples/sample-input.json --dry-run --output ./out
   ```
3. Agent parses the JSON output (`examples/sample-output.json` schema) and
   presents key engineering metrics, safety margins, and any flagged violations.
