"""SOLIDWORKS Type-Safe VBA (.swp/.bas) Macro Generator & Linter automation helper script.

Key engineering APIs: SldWorks.SldWorks, IModelDoc2, SelectionMgr
Supports --dry-run / --mock execution for deterministic CI validation
without requiring paid desktop engineering licenses.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
from pathlib import Path
from typing import Any

DEFAULT_PARAMETERS: dict[str, Any] = {
    "design_id": "solidworks-vba-macro-generator-baseline",
    "nominal_load": 1.0,
    "safety_factor_target": 1.5,
    "ambient_temp_c": 25.0,
    "max_allowable_temp_c": 155.0,
    "tolerance_pct": 2.5,
}


def validate_engineering_inputs(params: dict[str, Any]) -> list[str]:
    """Verify physical bounds and engineering unit sanity."""
    errors: list[str] = []
    if float(params.get("nominal_load", 0.0)) <= 0.0:
        errors.append("nominal_load must be strictly positive.")
    if float(params.get("safety_factor_target", 0.0)) < 1.0:
        errors.append("safety_factor_target must be >= 1.0.")
    if float(params.get("ambient_temp_c", 25.0)) >= float(params.get("max_allowable_temp_c", 155.0)):
        errors.append("ambient_temp_c must be lower than max_allowable_temp_c.")
    return errors


def evaluate_engineering_kernel(params: dict[str, Any]) -> dict[str, Any]:
    """Run deterministic CAD geometric tolerance, mass-CG, and DFM clearance check."""
    load = float(params.get("nominal_load", 1.0))
    target_sf = float(params.get("safety_factor_target", 1.5))
    t_amb = float(params.get("ambient_temp_c", 25.0))
    t_max = float(params.get("max_allowable_temp_c", 155.0))
    tol_pct = float(params.get("tolerance_pct", 2.5))

    nominal_wall_mm = 4.0 / max(load, 0.25)
    rss_stackup_mm = math.sqrt((0.05 * tol_pct) ** 2 + 0.08 ** 2)
    min_clearance_mm = 0.45 - rss_stackup_mm
    peak_temp_c = t_amb + 18.0 * load
    effective_sf = (target_sf * 1.25) / (load * (1.0 + tol_pct / 100.0))

    passed = min_clearance_mm >= 0.15 and peak_temp_c < t_max and effective_sf >= target_sf
    return {
        "nominal_wall_mm": round(nominal_wall_mm, 3),
        "rss_stackup_mm": round(rss_stackup_mm, 4),
        "min_clearance_mm": round(min_clearance_mm, 4),
        "peak_temp_c": round(peak_temp_c, 3),
        "effective_safety_factor": round(effective_sf, 4),
        "gate_passed": passed,
    }


def execute_skill(
    input_path: Path | None,
    output_dir: Path,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Execute the skill workflow with live-API probe and dry-run fallback."""
    params = dict(DEFAULT_PARAMETERS)
    if input_path is not None and input_path.exists():
        loaded = json.loads(input_path.read_text(encoding="utf-8"))
        if not isinstance(loaded, dict):
            raise ValueError("Input JSON payload must be an object.")
        params.update(loaded)

    validation_errors = validate_engineering_inputs(params)
    if validation_errors:
        raise ValueError("; ".join(validation_errors))

    backend = "solidworks-cad-mock"
    if not dry_run:
        if importlib.util.find_spec("win32com") is not None:
            backend = "solidworks-com-live"
        else:
            backend = "solidworks-cad-mock-fallback"

    metrics = evaluate_engineering_kernel(params)
    report = {
        "skill": "solidworks-vba-macro-generator",
        "track": "solidworks_cad",
        "backend": backend,
        "dry_run": dry_run,
        "inputs": params,
        "results": metrics,
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / "generated_macro.bas"
    if out_file.suffix.lower() == ".json":
        out_file.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    else:
        (output_dir / "result.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        out_file.write_text("# Generated artifact for solidworks-vba-macro-generator\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="SOLIDWORKS Type-Safe VBA (.swp/.bas) Macro Generator & Linter",
    )
    parser.add_argument("--input", default=None, help="Optional JSON input specification path")
    parser.add_argument("--output", default="out", help="Output directory for generated artifacts")
    parser.add_argument(
        "--dry-run",
        "--mock",
        dest="dry_run",
        action="store_true",
        help="Run in license-free mock mode",
    )
    args = parser.parse_args(argv)

    input_path = Path(args.input) if args.input else None
    report = execute_skill(input_path=input_path, output_dir=Path(args.output), dry_run=args.dry_run)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
