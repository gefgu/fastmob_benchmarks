from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

pytest.importorskip("matplotlib", reason="matplotlib not installed")

import importlib.util


_SCRIPT_PATH = Path(__file__).with_name("plot_comparison.py")
_SPEC = importlib.util.spec_from_file_location("plot_comparison", _SCRIPT_PATH)
assert _SPEC is not None and _SPEC.loader is not None
plot = importlib.util.module_from_spec(_SPEC)
sys.modules["plot_comparison"] = plot
_SPEC.loader.exec_module(plot)


def _write_result(path: Path, library: str, values: dict[str, float], architecture: str | None = None) -> None:
    metadata = {"library": library, "label": "full"}
    if architecture:
        metadata["cpu_model"] = architecture
    path.write_text(
        json.dumps(
            {
                "metadata": metadata,
                "stages": {
                    stage: {"status": "ok", "average_seconds": value} for stage, value in values.items()
                },
            }
        ),
        encoding="utf-8",
    )


def test_discover_benchmarks_reads_only_required_stages(tmp_path: Path):
    values = {stage: float(index + 1) for index, stage in enumerate(plot.STAGES)}
    _write_result(tmp_path / "trackintel_full.json", "trackintel", values)
    _write_result(tmp_path / "fastmob_pandas_full.json", "fastmob", values)

    found = plot.discover_benchmarks(tmp_path)

    assert len(found) == 1
    assert found[0].architecture == plot.LEGACY_RAW_ARCHITECTURE
    assert found[0].trackintel == values


def test_select_benchmarks_warns_data_is_reused_by_returned_mapping(tmp_path: Path):
    values = {stage: 1.0 for stage in plot.STAGES}
    benchmark = plot.Benchmark(plot.LEGACY_RAW_ARCHITECTURE, values, values, tmp_path / "trackintel_full.json")

    selected, fallback_for = plot.select_benchmarks(
        [benchmark],
        (plot.ARCHITECTURES["i7-10700"], plot.LEGACY_RAW_ARCHITECTURE),
    )

    assert fallback_for[plot.ARCHITECTURES["i7-10700"]] == plot.LEGACY_RAW_ARCHITECTURE
    assert selected[0].trackintel == values


def test_plot_benchmarks_writes_pdf(tmp_path: Path):
    values = {stage: float(index + 1) for index, stage in enumerate(plot.STAGES)}
    benchmark = plot.Benchmark(plot.LEGACY_RAW_ARCHITECTURE, values, values, tmp_path / "source.json")
    output = tmp_path / "plot.pdf"

    plot.plot_benchmarks([benchmark], output)

    assert output.is_file()
    assert output.stat().st_size > 0
