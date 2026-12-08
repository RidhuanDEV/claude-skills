"""Measure casual Indonesian requests: is an acceptable skill selected at all? Reports numbers; never a pass gate.

    python evals/measure_casual_routing.py [--show-misses]

The set was written before it was first run and is score only: do not tune the router or the owner model on it.
A skill counts when it is the primary, a supporting or a risk reviewer.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shadow-monarch" / "scripts"))
import skill_router  # noqa: E402

FIXTURE = ROOT / "evals" / "fixtures" / "routing-casual-id-2026-12-08.json"


def selected(prompt: str) -> list[str]:
    decision = skill_router.route_prompt(prompt)["routing_decision"]
    return [decision["primary_skill"], *decision["supporting_skills"], *decision["risk_review_skills"]]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--show-misses", action="store_true")
    args = parser.parse_args()
    cases = json.loads(FIXTURE.read_text(encoding="utf-8"))
    misses = [(case, selected(case["prompt"])) for case in cases]
    misses = [(case, got) for case, got in misses if not set(case["expect_any"]) & set(got)]
    print(f"casual-id: {len(cases) - len(misses)}/{len(cases)} reach an acceptable skill")
    if args.show_misses:
        for case, got in misses:
            print(f"  {case['prompt']!r}: got {got}, wanted one of {case['expect_any']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
