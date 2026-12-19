"""Offline entry for: Kitchen Perfumery: An Inspired-By Black Opium Recipe"""
import os
from pathlib import Path

ENTRY = "Inspired-by only, not the original formula. 10 g batch: perfumer's alcohol 8.50 g; coffee CO2/absolute 0.25 g; vanilla absolute/oleoresin 0.35 g; jasmine absolute 0.12 g; orange blossom absolute 0.10 g; skin-safe pear accord 0.25 g; pink pepper essential oil 0.03 g; patchouli essential oil 0.20 g; cedarwood essential oil 0.20 g. Use only skin-safe, IFRA-compliant materials; obey every supplier limit, reduce any ingredient above its limit, and top up with alcohol. Weigh aromatics into glass, add alcohol last, cap and shake gently. Macerate cool and dark 14 days, shaking daily in week one; rest 48 hours, filter if cloudy, then cure 7 more days. Patch-test on inner elbow for 24-48 hours; stop if irritation occurs. Flammable: keep from flame, heat, eyes and children; do not ingest. Avoid if pregnant or allergic unless a clinician approves. Label and date; not for sale."

assert len(ENTRY) <= 1000

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir) / "entry.txt"
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        target = Path("/output/entry.txt")
    else:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    print(ENTRY)

if __name__ == "__main__":
    main()
