"""Reads checkpoint JSONs and prints formatted `time(memory)` cells for the
three measures tables. Not part of the benchmark harness itself -- a helper
for transcribing results into the .tex tables.

Refuses checkpoints that do not record which data ordering they were measured
on (``data_order``) or that were measured with a different method than the
current protocol (see METHODOLOGY.md); pass ``--allow-legacy`` to print them
anyway, flagged ``[LEGACY]``.
"""
import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.sysinfo import build_env_slug  # noqa: E402

DEFAULT_CKPT_DIR = Path(__file__).parent / "results" / build_env_slug() / "checkpoints"  # this host's results
CURRENT_METHODS = {"vmhwm_reset", "unavailable"}


def cell(ckpt_dir: Path, library: str, name: str, backend: str | None, order: str, allow_legacy: bool) -> str:
    suffix = "_sorted" if order == "sorted" else ""
    fname = f"measures_{library}_{backend + '_' if backend else ''}{name}{suffix}.json"
    path = ckpt_dir / fname
    if not path.exists():
        return f"MISSING({fname})"
    data = json.loads(path.read_text())
    legacy = not data.get("data_order") or data.get("memory_method") not in CURRENT_METHODS
    if legacy and not allow_legacy:
        return f"STALE({fname}: no data_order/current memory method; rerun)"
    status = data["status"]
    if status == "timeout":
        return ">timeout"
    if status != "ok":
        return status.upper()
    t = data["average_seconds"]
    sd = data.get("stdev_seconds")
    m = data.get("operation_memory_mb")
    if m is None:
        m = data.get("operation_rss_delta_mb")
    time_text = f"{t:.2f}s" + (f"±{sd:.2f}" if isinstance(sd, (int, float)) else "")
    out = f"{time_text}(n/a)" if m is None else f"{time_text}({m:.1f}MB)"
    return out + (" [LEGACY]" if legacy else "")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="+", help="measure names to look up")
    parser.add_argument("--ckpt-dir", type=Path, default=DEFAULT_CKPT_DIR)
    parser.add_argument("--order", choices=["raw", "sorted"], default="raw")
    parser.add_argument("--allow-legacy", action="store_true")
    parser.add_argument("--libraries", nargs="*", default=["skmob", "movingpandas", "ptrail", "humobi", "trackintel", "transbigdata", "tracktable"])
    args = parser.parse_args()

    for name in args.names:
        print(f"== {name} ({args.order}) ==")
        print("  fastmob pandas:", cell(args.ckpt_dir, "fastmob", name, "pandas", args.order, args.allow_legacy))
        print("  fastmob polars:", cell(args.ckpt_dir, "fastmob", name, "polars", args.order, args.allow_legacy))
        for lib in args.libraries:
            c = cell(args.ckpt_dir, lib, name, None, args.order, args.allow_legacy)
            if not c.startswith("MISSING"):
                print(f"  {lib}: {c}")


if __name__ == "__main__":
    main()
