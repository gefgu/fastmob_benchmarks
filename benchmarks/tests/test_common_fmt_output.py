"""Tests for the shared formatting/output helpers (benchmarks/_common/{fmt,output,sysinfo}.py)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from benchmarks._common import fmt, output, sysinfo


def test_size_label_never_prints_the_full_sentinel():
    assert output.size_label(output.FULL_SIZE) == "full"  # regression: captions used to say "at -1 rows"
    assert output.size_label(4_000_000) == "4M"
    assert output.size_label(10_000) == "10k"
    assert output.size_label(1234) == "1234"


def test_tex_escape_escapes_backslash_first():
    assert fmt.tex_escape("a_b & 5% $x$ #1 {y} ~z ^w") == (
        r"a\_b \& 5\% \$x\$ \#1 \{y\} \textasciitilde{}z \textasciicircum{}w"
    )
    assert fmt.tex_escape("a\\b") == r"a\textbackslash{}b"


def test_fmt_pair_and_speedup():
    ok = {"status": "ok", "average_seconds": 2.0, "operation_memory_mb": 10.0}
    fast = {"status": "ok", "average_seconds": 0.5, "operation_memory_mb": 1.0}
    assert fmt.fmt_pair(ok) == "2.0000 / 10.0"
    assert fmt.fmt_pair(ok, flag="*").endswith("*")
    assert fmt.fmt_pair({"status": "timeout"}) == ">timeout"
    assert fmt.fmt_pair(None) == "n/a"
    assert fmt.fmt_speedup(ok, fast) == "4.0x"
    assert fmt.fmt_speedup(ok, {"status": "ok", "average_seconds": 0}) == "n/a"


def test_atomic_write_json_and_csv_and_latex(tmp_path: Path):
    target = tmp_path / "deep" / "x.json"
    output.atomic_write_json({"b": 1, "a": [1, 2]}, target)
    assert json.loads(target.read_text()) == {"a": [1, 2], "b": 1}
    assert not list(target.parent.glob("tmp*"))  # no leftover temp file

    rows = [{"op": "filter", "t": "1.0 / 2.0"}]
    output.write_csv_rows(tmp_path / "t.csv", rows)
    assert (tmp_path / "t.csv").read_text().splitlines()[0] == "op,t"

    output.write_latex_table(
        tmp_path / "t.tex", caption=f"Results at {output.size_label(-1)} rows", label="tab:x",
        columns=[("op", "Operation"), ("t", "s / MB")], rows=rows, note="n/a: no analogue.",
    )
    tex = (tmp_path / "t.tex").read_text()
    assert "at full rows" in tex and "-1" not in tex
    assert r"\toprule" in tex and r"\textit{Note:} n/a: no analogue." in tex


def test_cpu_slug_and_env_slug():
    info = {"model": "Intel(R) Xeon(R) Silver 4316 CPU @ 2.30GHz", "cores": 40}
    assert sysinfo.cpu_slug(info) == "intel_xeon_silver_4316_40c"
    slug = sysinfo.build_env_slug(info, threads="1")
    assert slug.endswith("intel_xeon_silver_4316_40c_threads1") and slug.startswith("py")
    assert sysinfo.detect_cpu_info()["cores"] >= 1
