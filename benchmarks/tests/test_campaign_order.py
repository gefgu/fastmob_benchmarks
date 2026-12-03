from collections import Counter
from itertools import pairwise

import pytest

from benchmarks._common import runner
from benchmarks.measures import run_table_benchmarks as measures
from benchmarks.preprocessing import run_table_benchmarks as preprocessing
from benchmarks.sparkmobility import run_table_benchmarks as sparkmobility


@pytest.mark.parametrize(("module", "selection", "name"), [
    (preprocessing, ["--operations", "compress", "stay_locations", "--order", "both", "--sizes", "100"], "operation"),
    (measures, ["--names", "jump_lengths", "radius_of_gyration", "--order", "both"], "name"),
    (sparkmobility, ["--names", "od_matrix", "stay_grid", "--orders", "raw", "sorted"], "name"),
])
def test_case_pairs_are_adjacent_and_seeded(module, selection, name):
    def build(seed):
        return module.build_cases(module.parse_args([*selection, "--pair-seed", str(seed)]))

    cases = build(42)
    assert build(42) == cases
    assert {case.pair_first for case in cases} == {"raw", "sorted"}
    assert any(a.order != b.order for a, b in zip(cases, build(59), strict=True))

    def subject(case):
        return getattr(case, name), case.library, case.backend

    assert set(Counter(subject(case) for case in cases).values()) == {2}
    for first, second in list(pairwise(cases))[::2]:
        assert subject(first) == subject(second)
        assert (first.pair_position, second.pair_position) == (1, 2)
        assert first.order != second.order
        assert first.order == first.pair_first == second.pair_first


def test_presorted_flag_depends_on_callable_signature(monkeypatch):
    def accepts_is_sorted(value, *, is_sorted=False):
        pass

    def accepts_presorted(value, *, presorted=False):
        pass

    def no_flag(value, **kwargs):
        pass

    for operation in ("filter", "outlier_hampel", "segment_stop", "simplify_douglas_peucker"):
        for function, flag in ((accepts_is_sorted, "is_sorted"), (accepts_presorted, "presorted"), (no_flag, None)):
            monkeypatch.setattr(preprocessing, "import_metric", lambda *args: function)
            for order in ("raw", "sorted"):
                case = preprocessing.Case("fastmob", operation, 100, "pandas", order)
                _, kwargs = preprocessing.preprocessing_callable(case)
                assert {key for key in kwargs if key in {"is_sorted", "presorted"}} == (
                    {flag} if flag and order == "sorted" else set()
                )
    assert runner.presorted_kwargs(accepts_presorted, "none") == {}


def test_distances_have_one_fixed_pair_per_backend(tmp_path):
    args = preprocessing.parse_args([
        "--operations", "distance_dtw", "distance_lcss", "--sizes", "10", "20", "-1",
        "--order", "both", "--data-path", str(tmp_path / "geolife_sorted_full.csv"),
    ])
    cases = preprocessing.build_cases(args)
    assert len(cases) == 4
    assert {(case.operation, case.backend) for case in cases} == {
        (name, backend) for name in ("distance_dtw", "distance_lcss") for backend in ("pandas", "polars")
    }
    for case in cases:
        assert case.order == "none" and case.rung is None and case.pair_first is None
        assert case.checkpoint_name.endswith("_fixed_pair.json")
        result = preprocessing.measure_case(case, args, censor={"status": "skipped"})
        assert result["size"] == "fixed_pair"
        assert result["data_file"] == "geolife_sorted_full.csv"
