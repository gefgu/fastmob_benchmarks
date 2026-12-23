#!/usr/bin/env python3
"""Build the paper's network-table tabular (journal/paper/network_tabular.tex) from the local network results.

Inputs: benchmarks/network/results/<host>/tables/network_table.tex (fastmob, TransBigData, stplanr/OSRM; the
"~" extrapolated cells come from there) and benchmarks/network/results/r5py_results.json (r5py, median of the
timed runs). Fastmob's travel-time-matrix cells reuse its "Network distances" measurement for the same number
of OD pairs (100 x 100 = 10,000 and 1,000 x 1,000 = 1,000,000 pairs).

    python scripts/make_paper_network_table.py [--host SLUG] [--out PATH]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT.parent / "journal" / "paper" / "network_tabular.tex"
CELL = re.compile(r"^(~?)([\d.]+) / (~?)([\d.]+)$")


def parse_generated(path: Path) -> dict[tuple[str, str], list[str]]:
    rows, group = {}, None
    for line in path.read_text().splitlines():
        m = re.search(r"\\multirow\{3\}\{\*\}\{([^}]*)\}", line)
        if m:
            group = m.group(1)
        if "&" not in line or line.lstrip().startswith(("\\textbf", "\\begin")):
            continue
        cells = [c.strip().rstrip("\\").strip() for c in line.replace("\\multirow{3}{*}{" + (group or "") + "}", "").split("&")]
        cells = [c for c in cells if c != ""]
        if group and len(cells) >= 4:
            cells = [c.replace(r"\textasciitilde{}", "~") for c in cells]
            rows[(group, cells[0])] = cells[1:4]
    return rows


def fmt(cell: str) -> str:
    if cell == "n/a":
        return "n/a"
    m = CELL.match(cell)
    if not m:
        raise ValueError(cell)
    approx, t, _, mem = m.groups()
    tilde = r"\textasciitilde{}" if approx else ""
    mem_f = float(mem)
    mem_s = f"{mem_f:.1f}" if mem_f < 10 else f"{round(mem_f):,}"
    return f"{tilde}{float(t):.2f} / {tilde}{mem_s}"


def r5py_cell(seconds: float, mb: float) -> str:
    return f"{seconds:.1f} / {round(mb):,}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="py312_intel_xeon_silver_4316_40c")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    a = ap.parse_args()
    net = ROOT / "benchmarks" / "network"
    g = parse_generated(net / "results" / a.host / "tables" / "network_table.tex")
    r5 = json.loads((net / "results" / "r5py_results.json").read_text())

    def get(group: str, scale: str) -> list[str]:
        for (gr, sc), cells in g.items():
            if gr.startswith(group) and sc.startswith(scale):
                return cells
        raise KeyError((group, scale))

    out = [r"\begin{tabular}{llrrrr}", r"\toprule",
           r"\textbf{Operation} & \textbf{Scale} & \textbf{Fastkit} & \textbf{TransBigData} & \textbf{stplanr} & \textbf{r5py} \\", r"\midrule"]

    def block(title: str, rows: list[tuple[str, list[str], str]]) -> None:
        for i, (label, cells, r5cell) in enumerate(rows):
            lead = rf"\multirow{{{len(rows)}}}{{*}}{{{title}}}" if i == 0 else ""
            out.append(f"{lead} & {label} & " + " & ".join(fmt(c) for c in cells) + f" & {r5cell} \\\\")
        out.append(r"\midrule")

    scales = [("1 km\\textsuperscript{2}", "1 km"), ("25 km\\textsuperscript{2}", "25 km"), ("225 km\\textsuperscript{2}", "225 km")]
    # r5py parses an OSM extract and builds its network in one call, so its time appears on the build row only.
    r5_build = r5py_cell(r5["build_network_s"], r5["build_peak_rss_mb"])
    block("Fetch road data", [(lab, get("Build Road Network (Fetch", key), "n/a") for lab, key in scales])
    block("Build network", [(lab, get("Build Road Network (CH", key), r5_build if key == "225 km" else "n/a") for lab, key in scales])
    block("Snap to graph", [(f"{n} GPS points", get("Snap", f"{n} GPS"), "n/a") for n in ("10,000", "100,000", "1,000,000")])
    dist = {n: get("Compute Network Distances", f"{n} OD") for n in ("10,000", "100,000", "1,000,000")}
    block("Network distances", [(f"{n} OD pairs", dist[n], "n/a") for n in dist])
    block("Route geometry", [(f"{n} queries", get("Route Geometry", f"{n} queries"), "n/a") for n in ("1,000", "10,000", "100,000")])
    block("Desire lines", [(f"{n} OD pairs", get("OD Desire Lines", f"{n} OD"), "n/a") for n in ("1,000", "10,000", "100,000")])
    mat = [("100 $\\times$ 100 OD pairs", dist["10,000"][0], r5py_cell(r5["ttm_100x100_s"], r5["peak_rss_mb"])),
           ("1,000 $\\times$ 1,000 OD pairs", dist["1,000,000"][0], r5py_cell(r5["ttm_1000x1000_s"], r5["peak_rss_mb"]))]
    for i, (label, fm, r5cell) in enumerate(mat):
        lead = r"\multirow{2}{*}{Travel-time matrix}" if i == 0 else ""
        out.append(f"{lead} & {label} & {fmt(fm)} & n/a & n/a & {r5cell} \\\\")
    out += [r"\bottomrule", r"\end{tabular}"]
    Path(a.out).write_text("\n".join(out) + "\n")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
