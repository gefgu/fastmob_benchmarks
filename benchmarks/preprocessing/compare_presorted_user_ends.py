"""Compare presorted integer UID boundaries on a GeoLife Parquet file.

Use the Fastmob development environment with a release build of its extension.
Pass the sorted GeoLife Parquet path. Set RAYON_NUM_THREADS before running to
compare the same input with different worker counts.
"""

import argparse
import os
from functools import partial
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter

import narwhals as nw
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

from fastmob._core import compute_presorted_user_ends, value_run_boundaries
from fastmob.utils._grouping import _build_presorted_user_ends


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parquet", type=Path)
    parser.add_argument("--uid-column", default="user")
    parser.add_argument("--uid-dtype", choices=("int16", "int64"), help="Cast the UID column before timing")
    parser.add_argument("--repeats", type=int, default=31)
    parser.add_argument("--loop", choices=("simd", "existing"), help="Loop a single Rust scan for perf stat")
    parser.add_argument("--seconds", type=float, default=10, help="Duration of the scan loop")
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error("--repeats must be positive")

    if not 0 < args.seconds < float("inf"):
        parser.error("--seconds must be positive and finite")

    table = pq.read_table(args.parquet, columns=[args.uid_column]).combine_chunks()
    uids = table[args.uid_column].chunk(0)
    if not pa.types.is_integer(uids.type) or uids.null_count:
        parser.error("expected non-null integer UIDs")
    if args.uid_dtype:
        uids = pc.cast(uids, pa.type_for_alias(args.uid_dtype), safe=True)
        table = pa.table({args.uid_column: uids})
    if len(uids) < 1 or pc.any(pc.less(uids.slice(1), uids.slice(0, len(uids) - 1))).as_py():
        parser.error("expected a nonempty UID column sorted in ascending order")

    threads = os.environ.get("RAYON_NUM_THREADS", "default")
    if args.loop:
        scan = partial(compute_presorted_user_ends if args.loop == "simd" else value_run_boundaries, uids)
        scan()
        print(f"Scanning {len(uids):,} preloaded {uids.type} UIDs ({args.loop}, Rayon threads={threads})", flush=True)
        count = 0
        start = now = perf_counter()
        while now - start < args.seconds:
            scan()
            count += 1
            now = perf_counter()
        elapsed = now - start
        print(f"{count} scans in {elapsed:.2f} s, {elapsed * 1_000 / count:.2f} ms/scan, "
              f"{uids.nbytes * count / elapsed / 1e9:.2f} GB/s of input")
        return

    df = nw.from_native(table, eager_only=True)

    def existing():
        starts, ends = value_run_boundaries(uids)
        return pc.take(uids, pa.array(starts)), pa.array(ends)

    def arrow():
        encoded = pc.run_end_encode(uids)
        return encoded.values, pc.cast(encoded.run_ends, pa.uint64())

    def simd():
        return _build_presorted_user_ends(df, uids)

    methods = {
        "existing Rust": existing,
        "Arrow run_end_encode": arrow,
        "SIMD bitmask": simd,
    }
    expected_labels, expected_ends = arrow()
    for name, method in methods.items():
        labels, ends = method()
        assert labels.equals(expected_labels) and ends.equals(expected_ends), name

    timings = {name: [] for name in methods}
    order = list(methods)
    rng = Random(0)
    for _ in range(args.repeats):
        rng.shuffle(order)
        for name in order:
            start = perf_counter()
            methods[name]()
            timings[name].append((perf_counter() - start) * 1_000)

    print(f"{len(uids):,} rows, {len(expected_ends)} users, {uids.type}, Rayon threads={threads}")
    simd_median = median(timings["SIMD bitmask"])
    for name, samples in timings.items():
        elapsed = median(samples)
        print(f"{name:20} {elapsed:8.2f} ms median  {elapsed / simd_median:6.2f}x vs SIMD")


if __name__ == "__main__":
    main()
