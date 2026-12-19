#!/usr/bin/env python3
"""Entry generator: Kitchen Perfumery, an inspired-by Black Opium recipe."""

import os
from pathlib import Path

PARTS = [
    "Inspired-by only, not the original formula. 10 g batch: ",
    "perfumer's alcohol 8.50 g; coffee CO2/absolute 0.25 g; ",
    "vanilla absolute/oleoresin 0.35 g; jasmine absolute 0.12 g; ",
    "orange blossom absolute 0.10 g; skin-safe pear accord 0.25 g; ",
    "pink pepper essential oil 0.03 g; patchouli essential oil 0.20 g; ",
    "cedarwood essential oil 0.20 g. ",
    "Use only skin-safe, IFRA-compliant materials; obey every supplier limit, ",
    "reduce any ingredient above its limit, and top up with alcohol. ",
    "Weigh aromatics into glass, add alcohol last, cap and shake gently. ",
    "Macerate cool and dark 14 days, shaking daily in week one; ",
    "rest 48 hours, filter if cloudy, then cure 7 more days. ",
    "Patch-test on inner elbow for 24-48 hours; stop if irritation occurs. ",
    "Flammable: keep from flame, heat, eyes and children; do not ingest. ",
    "Avoid if pregnant or allergic unless a clinician approves. ",
    "Label and date; not for sale.",
]
RECIPE = "".join(PARTS)
MAX_CHARS = 1000


def validate(recipe: str) -> None:
    if len(recipe) > MAX_CHARS:
        raise ValueError(f"the recipe runs over {MAX_CHARS} characters")
    if "\n" in recipe:
        raise ValueError("the recipe must stay in one paragraph")


def choose_folder() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    sandbox = Path("/output")
    if sandbox.is_dir() and os.access(sandbox, os.W_OK):
        return sandbox
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(RECIPE)
    folder = choose_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(RECIPE + "\n", encoding="utf-8")
    try:
        destination.chmod(0o644)
    except OSError:
        pass  # permissions are best-effort in the sandbox
    print(RECIPE)


if __name__ == "__main__":
    main()
