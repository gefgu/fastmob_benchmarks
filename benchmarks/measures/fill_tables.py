"""Reads checkpoint JSONs and prints formatted `time(memory)` cells for the
three measures tables. Not part of the benchmark harness itself -- a
one-off helper for transcribing results into the .tex tables by hand.
"""
import argparse
import json
from pathlib import Path

CKPT_DIR = Path(__file__).parent / "results" / "py313_intel_xeon_silver_4316_40c" / "checkpoints"


def cell(library: str, name: str, backend: str | None = None) -> str:
    fname = f"measures_{library}_{backend + '_' if backend else ''}{name}.json"
    path = CKPT_DIR / fname
    if not path.exists():
        return f"MISSING({fname})"
    data = json.loads(path.read_text())
    status = data["status"]
    if status != "ok":
        return status.upper()
    t = data["average_seconds"]
    m = data.get("operation_memory_mb")
    if m is None:
        m = data.get("operation_rss_delta_mb")
    if m is None:
        return f"{t:.2f}s(n/a)"
    return f"{t:.2f}s({m:.1f}MB)"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="+", help="measure names to look up")
    parser.add_argument("--libraries", nargs="*", default=["skmob", "movingpandas", "ptrail", "humobi", "trackintel", "transbigdata", "tracktable"])
    args = parser.parse_args()

    for name in args.names:
        print(f"== {name} ==")
        print("  fastmob pandas:", cell("fastmob", name, "pandas"))
        print("  fastmob polars:", cell("fastmob", name, "polars"))
        for lib in args.libraries:
            c = cell(lib, name)
            if not c.startswith("MISSING"):
                print(f"  {lib}: {c}")


if __name__ == "__main__":
    main()
