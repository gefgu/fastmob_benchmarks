# Benchmark results

Each exact comparison uses the largest rung per operation where both subjects completed and V0 passed.

| Host | Code | Fastmob environment | Backend | Library environment | Mode | Order | Threads | Cases | Fastmob wins | Geomean speedup | Speedup range | Cold memory ratio | Steady memory ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | humobi-0.1.17+fd7f3796 | default | indexed | default | 4 | 4 | 366.95x | 104.11x–1,093.16x | 4.38x | 4.36x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | ptrail-1.0+0c631600 | default | indexed | default | 2 | 2 | 428.06x | 129.62x–1,413.59x | 2.27x | 2.32x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | scikit-mobility-1.3.1+84237334 | default | indexed | default | 11 | 11 | 218.62x | 109.15x–565.37x | 2.52x | 2.46x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | transbigdata-0.5.3+b6de8cb6 | default | indexed | default | 1 | 1 | 19.48x | 19.48x–19.48x | 2.71x | 4.43x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | humobi-0.1.17+fd7f3796 | default | indexed | default | 4 | 4 | 397.28x | 109.90x–1,218.75x | 2.48x | 2.69x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | ptrail-1.0+0c631600 | default | indexed | default | 2 | 2 | 524.09x | 144.03x–1,907.10x | 1.57x | 1.62x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | scikit-mobility-1.3.1+84237334 | default | indexed | default | 11 | 11 | 241.69x | 110.89x–630.32x | 1.56x | 1.69x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | transbigdata-0.5.3+b6de8cb6 | default | indexed | default | 1 | 1 | 23.22x | 23.22x–23.22x | 1.48x | 2.39x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | humobi-0.1.17+fd7f3796 | default | presorted | default | 4 | 4 | 779.77x | 291.55x–1,789.16x | 9.79x | 12.72x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | ptrail-1.0+0c631600 | default | presorted | default | 2 | 2 | 1,054.74x | 205.04x–5,425.65x | 4.75x | 11.04x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | scikit-mobility-1.3.1+84237334 | default | presorted | default | 14 | 14 | 497.77x | 141.25x–1,333.80x | 6.47x | 7.43x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | transbigdata-0.5.3+b6de8cb6 | default | presorted | default | 1 | 1 | 37.37x | 37.37x–37.37x | 8.09x | 8.83x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | humobi-0.1.17+fd7f3796 | default | presorted | default | 4 | 4 | 908.11x | 321.42x–2,144.72x | 3.38x | 3.85x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | ptrail-1.0+0c631600 | default | presorted | default | 2 | 2 | 1,276.32x | 243.12x–6,700.31x | 2.36x | 3.11x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | scikit-mobility-1.3.1+84237334 | default | presorted | default | 14 | 14 | 706.77x | 230.49x–1,800.96x | 2.26x | 2.46x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | transbigdata-0.5.3+b6de8cb6 | default | presorted | default | 1 | 1 | 71.05x | 71.05x–71.05x | 1.96x | 2.36x |

Ratios divide the comparison library's mean seconds or memory delta by fastmob's. Memory uses the largest rung with positive readings for each mode.

![Fastmob pandas geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · indexed · threads default · a5ac35364e7a](speedup_be249f418978.svg)

![Fastmob polars geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · indexed · threads default · a5ac35364e7a](speedup_b96d6183f9f5.svg)

![Fastmob pandas geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · presorted · threads default · a5ac35364e7a](speedup_3a8212ea98b9.svg)

![Fastmob polars geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · presorted · threads default · a5ac35364e7a](speedup_5772b200f097.svg)

## Timeouts and larger-rung skips

| Host | Operation | Rung | Order | Threads | Fastmob | Library | Phase | Subject | Status | Timeout rung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | g182 |

888 comparison rows were excluded from exact ratios by correctness or equivalence checks.

<details><summary>Comparison details</summary>

| Suite | Operation | Rung | Order | Threads | Fastmob | Library | Status | Fastmob s | Library s | Speedup | Correctness | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0083 | 12.1546 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0083 | 0.4316 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0083 | 1.2236 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0083 | 1.6241 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0105 | 12.1546 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0105 | 0.4316 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0105 | 1.2236 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0105 | 1.6241 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0637 | 151.4595 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0637 | 18.9184 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0637 | 15.0042 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0637 | 19.1680 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0446 | 151.4595 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0446 | 18.9184 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0446 | 15.0042 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0446 | 19.1680 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1757 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1757 | 180.6858 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1757 | 45.4845 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1757 | 58.6591 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1632 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1632 | 180.6858 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1632 | 45.4845 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1632 | 58.6591 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0179 | 47.8341 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0179 | 2.4483 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0179 | 4.8253 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0179 | 6.2252 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0194 | 47.8341 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0194 | 2.4483 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0194 | 4.8253 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0194 | 6.2252 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0045 | 12.1324 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0045 | 0.4323 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0045 | 1.2355 | 277.37x | pass |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0045 | 1.5923 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0054 | 12.1324 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0054 | 0.4323 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 1.2355 | 227.04x | pass |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0054 | 1.5923 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0324 | 149.7499 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0324 | 18.5085 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0324 | 14.6455 | 451.87x | pass |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0324 | 19.0531 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0173 | 149.7499 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0173 | 18.5085 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0173 | 14.6455 | 847.82x | pass |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0173 | 19.0531 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0595 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0595 | 184.6557 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0595 | 44.5272 | 747.85x | pass |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0595 | 57.9228 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0401 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0401 | 184.6557 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0401 | 44.5272 | 1,111.18x | pass |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0401 | 57.9228 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0087 | 47.1440 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0087 | 2.4618 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0087 | 4.7994 | 550.99x | pass |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0087 | 6.1427 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0091 | 47.1440 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0091 | 2.4618 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0091 | 4.7994 | 525.24x | pass |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0091 | 6.1427 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | frequency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0074 | 2.9053 | n/a | unverified |  |
| measures | frequency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0096 | 2.9053 | n/a | unverified |  |
| measures | frequency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0639 | 36.4707 | n/a | unverified |  |
| measures | frequency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0621 | 36.4707 | n/a | unverified |  |
| measures | frequency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1984 | 112.3302 | n/a | unverified | output row count differs |
| measures | frequency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1902 | 112.3302 | n/a | unverified | output row count differs |
| measures | frequency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0172 | 11.9336 | n/a | unverified |  |
| measures | frequency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0229 | 11.9336 | n/a | unverified |  |
| measures | frequency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0043 | 2.9097 | n/a | unverified |  |
| measures | frequency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0057 | 2.9097 | n/a | unverified |  |
| measures | frequency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0203 | 36.4964 | n/a | unverified |  |
| measures | frequency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 36.4964 | n/a | unverified |  |
| measures | frequency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0622 | 111.6688 | n/a | unverified | output row count differs |
| measures | frequency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0529 | 111.6688 | n/a | unverified | output row count differs |
| measures | frequency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0085 | 11.7892 | n/a | unverified |  |
| measures | frequency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 11.7892 | n/a | unverified |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0113 | 2.2093 | 195.35x | pass |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0113 | 0.0978 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0143 | 2.2093 | 154.53x | pass |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0143 | 0.0978 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0778 | 26.6261 | 342.09x | pass |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0778 | 1.0284 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0544 | 26.6261 | 489.39x | pass |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0544 | 1.0284 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2757 | 81.1968 | 294.49x | pass |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2757 | 3.4270 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1962 | 81.1968 | 413.94x | pass |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1962 | 3.4270 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0251 | 8.7932 | 349.87x | pass |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0251 | 0.3333 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0251 | 8.7932 | 350.96x | pass |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0251 | 0.3333 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0085 | 2.2436 | 265.16x | pass |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0085 | 0.0867 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 2.2436 | 204.92x | pass |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0109 | 0.0867 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0415 | 26.3144 | 634.52x | pass |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0415 | 0.8905 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0218 | 26.3144 | 1,206.98x | pass |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0218 | 0.8905 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1128 | 79.5670 | 705.63x | pass |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1128 | 2.9820 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0442 | 79.5670 | 1,800.96x | pass |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0442 | 2.9820 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0147 | 8.8200 | 598.96x | pass |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0147 | 0.2915 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0137 | 8.8200 | 643.45x | pass |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0137 | 0.2915 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | homes_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0115 | 2.2176 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0053 | 2.2176 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0393 | 26.6738 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0229 | 26.6738 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1261 | 80.4213 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0566 | 80.4213 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 8.8809 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 8.8809 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0129 | 2.1890 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0055 | 2.1890 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0490 | 26.3327 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 26.3327 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1267 | 81.2655 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0562 | 81.2655 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0232 | 8.8306 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0105 | 8.8306 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 1.8413 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0172 | 1.8413 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0780 | 23.2390 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0757 | 23.2390 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2434 | 73.9139 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2135 | 73.9139 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0285 | 7.6211 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0333 | 7.6211 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0064 | 1.8948 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0129 | 1.8948 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0390 | 23.4086 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0389 | 23.4086 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1167 | 73.4326 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0901 | 73.4326 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0144 | 7.5289 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0193 | 7.5289 | n/a | unverified | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0086 | 2.1453 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0086 | 12.1413 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0086 | 0.4243 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 1.2178 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0086 | 0.0070 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0086 | 2.3077 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0086 | 0.0515 | 5.97x | pass | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0109 | 2.1453 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0109 | 12.1413 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0109 | 0.4243 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 1.2178 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0109 | 0.0070 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0109 | 2.3077 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0109 | 0.0515 | 4.73x | pass | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0725 | 25.2045 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0725 | 149.5486 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0725 | 18.7740 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0725 | 14.6359 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0725 | 0.9477 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0725 | 28.0590 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0725 | 0.7406 | 10.22x | pass | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0590 | 25.2045 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0590 | 149.5486 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0590 | 18.7740 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0590 | 14.6359 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0590 | 0.9477 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0590 | 28.0590 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0590 | 0.7406 | 12.55x | pass | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1876 | 85.9230 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1876 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1876 | 188.7531 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1876 | 44.6207 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.1876 | 8.7695 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1876 | 86.5675 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1876 | 3.6545 | 19.48x | pass | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1574 | 85.9230 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1574 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1574 | 188.7531 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1574 | 44.6207 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1574 | 8.7695 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1574 | 86.5675 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1574 | 3.6545 | 23.22x | pass | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0204 | 8.3246 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0204 | 46.9439 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0204 | 2.4325 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0204 | 4.8410 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0204 | 0.0619 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0204 | 8.7424 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0204 | 0.2111 | 10.34x | pass | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0240 | 8.3246 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0240 | 46.9439 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0240 | 2.4325 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0240 | 4.8410 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0240 | 0.0619 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0240 | 8.7424 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0240 | 0.2111 | 8.79x | pass | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0049 | 1.3015 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0049 | 12.1999 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0049 | 0.4304 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0049 | 1.2203 | 250.04x | pass |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0049 | 0.0071 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0049 | 2.3289 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0049 | 0.0330 | 6.76x | pass | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0058 | 1.3015 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0058 | 12.1999 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0058 | 0.4304 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0058 | 1.2203 | 210.31x | pass |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0058 | 0.0071 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0058 | 2.3289 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0058 | 0.0330 | 5.68x | pass | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0272 | 15.5088 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0272 | 149.6266 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0272 | 18.3310 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0272 | 14.4926 | 532.42x | pass |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0272 | 0.9267 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0272 | 27.3385 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0272 | 0.4606 | 16.92x | pass | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0152 | 15.5088 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0152 | 149.6266 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0152 | 18.3310 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0152 | 14.4926 | 952.16x | pass |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0152 | 0.9267 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0152 | 27.3385 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0152 | 0.4606 | 30.26x | pass | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0653 | 48.7406 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0653 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0653 | 177.1743 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0653 | 43.8318 | 670.91x | pass |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0653 | 8.4987 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0653 | 85.6485 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0653 | 2.4416 | 37.37x | pass | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0344 | 48.7406 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0344 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0344 | 177.1743 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0344 | 43.8318 | 1,275.46x | pass |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0344 | 8.4987 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0344 | 85.6485 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0344 | 2.4416 | 71.05x | pass | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0110 | 5.1366 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0110 | 47.0950 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0110 | 2.3780 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0110 | 4.7756 | 435.86x | pass |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0110 | 0.0590 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0110 | 8.6518 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0110 | 0.1326 | 12.10x | pass | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0089 | 5.1366 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0089 | 47.0950 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0089 | 2.3780 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0089 | 4.7756 | 539.13x | pass |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0089 | 0.0590 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0089 | 8.6518 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0089 | 0.1326 | 14.96x | pass | output row count differs |
| measures | k_radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0085 | 4.5458 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0117 | 4.5458 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0739 | 54.4915 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0532 | 54.4915 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2290 | 166.0683 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2192 | 166.0683 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0270 | 18.1937 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0226 | 18.1937 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 4.5430 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 4.5430 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0292 | 53.9191 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0223 | 53.9191 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0803 | 164.6718 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0616 | 164.6718 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0104 | 18.3036 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0125 | 18.3036 | n/a | unverified |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0070 | 2.9896 | 426.40x | pass |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0070 | 1.6631 | 237.21x | pass |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0097 | 2.9896 | 308.82x | pass |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0097 | 1.6631 | 171.80x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0662 | 37.1394 | 561.03x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0662 | 20.8900 | 315.56x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0632 | 37.1394 | 587.51x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0632 | 20.8900 | 330.46x | pass |  |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2055 | 119.3309 | 580.70x | pass |  |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2055 | 66.9016 | 325.56x | pass | output row count differs |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1904 | 119.3309 | 626.69x | pass |  |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1904 | 66.9016 | 351.34x | pass | output row count differs |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0168 | 12.0546 | 716.77x | pass |  |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0168 | 6.8723 | 408.63x | pass |  |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0236 | 12.0546 | 510.15x | pass |  |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0236 | 6.8723 | 290.83x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0044 | 2.9795 | 670.37x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0044 | 1.6534 | 372.01x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0058 | 2.9795 | 515.01x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0058 | 1.6534 | 285.79x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0228 | 36.5301 | 1,601.40x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0228 | 20.9578 | 918.74x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0227 | 36.5301 | 1,609.04x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0227 | 20.9578 | 923.13x | pass |  |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0658 | 117.6962 | 1,789.16x | pass |  |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0658 | 66.4489 | 1,010.12x | pass | output row count differs |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0549 | 117.6962 | 2,144.72x | pass |  |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0549 | 66.4489 | 1,210.87x | pass | output row count differs |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0090 | 12.2099 | 1,355.82x | pass |  |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0090 | 6.7382 | 748.22x | pass |  |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0103 | 12.2099 | 1,186.35x | pass |  |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0103 | 6.7382 | 654.70x | pass |  |
| measures | max_distance_from_home | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0117 | 5.2611 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0163 | 5.2611 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0888 | 63.0595 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0625 | 63.0595 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3167 | 191.9306 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2482 | 191.9306 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0266 | 21.1036 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0271 | 21.1036 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 5.2986 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0112 | 5.2986 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0460 | 63.5049 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0242 | 63.5049 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1216 | 192.3180 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0494 | 192.3180 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0163 | 21.0554 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0148 | 21.0554 | n/a | unverified |  |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0080 | 12.2964 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0080 | 1.2373 | 154.82x | pass |  |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0078 | 12.2964 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0078 | 1.2373 | 159.39x | pass |  |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0622 | 150.5974 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0622 | 14.6217 | 235.08x | pass |  |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0421 | 150.5974 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0421 | 14.6217 | 347.41x | pass |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1771 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1771 | 44.5983 | 251.80x | pass |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1599 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1599 | 44.5983 | 278.98x | pass |  |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0179 | 47.3936 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0179 | 4.7767 | 266.61x | pass |  |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0163 | 47.3936 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0163 | 4.7767 | 293.27x | pass |  |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0040 | 12.1873 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0040 | 1.2347 | 307.82x | pass |  |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0028 | 12.1873 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0028 | 1.2347 | 441.80x | pass |  |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0197 | 148.9069 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0197 | 14.5207 | 736.50x | pass |  |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0139 | 148.9069 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0139 | 14.5207 | 1,048.32x | pass |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0580 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0580 | 44.2551 | 763.14x | pass |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0376 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0376 | 44.2551 | 1,176.56x | pass |  |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0086 | 47.8068 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 4.7422 | 551.91x | pass |  |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0054 | 47.8068 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 4.7422 | 871.24x | pass |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0075 | 3.7186 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0075 | 0.8114 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0045 | 3.7186 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0045 | 0.8114 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0513 | 44.7944 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0513 | 9.7661 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0240 | 44.7944 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0240 | 9.7661 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1325 | 136.7697 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1325 | 29.9483 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0961 | 136.7697 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0961 | 29.9483 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0154 | 15.0628 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0154 | 3.2546 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0097 | 15.0628 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0097 | 3.2546 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0077 | 3.5871 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0077 | 0.8078 | 105.20x | pass |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0045 | 3.5871 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0045 | 0.8078 | 177.79x | pass |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0507 | 43.6191 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0507 | 9.6907 | 191.02x | pass |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0349 | 43.6191 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0349 | 9.6907 | 277.84x | pass |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1391 | 131.2636 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1391 | 28.9137 | 207.81x | pass |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0960 | 131.2636 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0960 | 28.9137 | 301.14x | pass |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0206 | 14.4581 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0206 | 3.1715 | 154.17x | pass |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0094 | 14.4581 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0094 | 3.1715 | 337.51x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0061 | 0.5133 | 83.50x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0061 | 1.2683 | 206.32x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0061 | 1.2712 | 206.78x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0088 | 0.5133 | 58.02x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0088 | 1.2683 | 143.35x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0088 | 1.2712 | 143.67x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0598 | 6.3212 | 105.66x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0598 | 84.5674 | 1,413.59x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0598 | 15.2749 | 255.33x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0443 | 6.3212 | 142.55x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0443 | 84.5674 | 1,907.10x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0443 | 15.2749 | 344.47x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1876 | 19.5326 | 104.11x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 0.1876 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1876 | 46.7751 | 249.32x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1777 | 19.5326 | 109.90x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 0.1777 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1777 | 46.7751 | 263.18x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0162 | 2.0629 | 127.63x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0162 | 10.9564 | 677.88x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0162 | 5.1407 | 318.06x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0173 | 2.0629 | 119.48x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0173 | 10.9564 | 634.57x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0173 | 5.1407 | 297.74x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0034 | 0.5122 | 150.14x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0034 | 1.2558 | 368.14x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0034 | 1.2703 | 372.38x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0047 | 0.5122 | 109.81x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0047 | 1.2558 | 269.25x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0047 | 1.2703 | 272.35x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0156 | 6.1194 | 393.42x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0156 | 84.3922 | 5,425.65x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0156 | 15.4664 | 994.35x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0126 | 6.1194 | 485.85x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0126 | 84.3922 | 6,700.31x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0126 | 15.4664 | 1,227.95x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0342 | 18.8571 | 551.02x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 0.0342 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0342 | 45.6455 | 1,333.80x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0270 | 18.8571 | 698.58x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 0.0270 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0270 | 45.6455 | 1,690.98x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0062 | 2.0154 | 325.18x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0062 | 10.5490 | 1,702.10x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0062 | 5.0310 | 811.76x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0072 | 2.0154 | 280.48x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0072 | 10.5490 | 1,468.09x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0072 | 5.0310 | 700.16x | pass |  |
| measures | number_of_visits | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0069 | 0.1250 | n/a | unverified |  |
| measures | number_of_visits | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 0.1250 | n/a | unverified |  |
| measures | number_of_visits | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0631 | 1.4707 | n/a | unverified |  |
| measures | number_of_visits | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0632 | 1.4707 | n/a | unverified |  |
| measures | number_of_visits | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1903 | 4.6491 | n/a | unverified |  |
| measures | number_of_visits | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1879 | 4.6491 | n/a | unverified |  |
| measures | number_of_visits | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0172 | 0.4969 | n/a | unverified |  |
| measures | number_of_visits | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0241 | 0.4969 | n/a | unverified |  |
| measures | number_of_visits | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0032 | 0.1204 | n/a | unverified |  |
| measures | number_of_visits | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0049 | 0.1204 | n/a | unverified |  |
| measures | number_of_visits | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0134 | 1.4289 | n/a | unverified |  |
| measures | number_of_visits | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0121 | 1.4289 | n/a | unverified |  |
| measures | number_of_visits | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0376 | 4.4071 | n/a | unverified |  |
| measures | number_of_visits | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0254 | 4.4071 | n/a | unverified |  |
| measures | number_of_visits | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0063 | 0.4827 | n/a | unverified |  |
| measures | number_of_visits | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0066 | 0.4827 | n/a | unverified |  |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0412 | 3.4899 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0412 | 0.7053 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0077 | 3.4899 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0077 | 0.7053 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.6771 | 42.4531 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.6771 | 8.6107 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0819 | 42.4531 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0819 | 8.6107 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.2865 | 135.4313 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.2865 | 26.0429 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2993 | 135.4313 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2993 | 26.0429 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1948 | 13.6994 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1948 | 2.7727 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0228 | 13.6994 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0228 | 2.7727 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0423 | 3.4196 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0423 | 0.6805 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0075 | 3.4196 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0075 | 0.6805 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.6769 | 41.7311 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.6769 | 8.5980 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0853 | 41.7311 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0853 | 8.5980 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.3075 | 131.5882 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.3075 | 24.2656 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2852 | 131.5882 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2852 | 24.2656 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1902 | 13.7314 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1902 | 2.7264 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0231 | 13.7314 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0231 | 2.7264 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0071 | 2.8959 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0071 | 0.8902 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0071 | 1.0042 | 140.93x | pass |  |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0071 | 0.0806 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0071 | 1.6852 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0100 | 2.8959 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0100 | 0.8902 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0100 | 1.0042 | 100.87x | pass |  |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0100 | 0.0806 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0100 | 1.6852 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0823 | 34.5775 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0823 | 10.9478 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0823 | 11.9414 | 145.02x | pass |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0823 | 0.7535 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0823 | 19.8002 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0766 | 34.5775 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0766 | 10.9478 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0766 | 11.9414 | 155.84x | pass |  |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0766 | 0.7535 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0766 | 19.8002 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2641 | 108.4655 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2641 | 33.2513 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2641 | 36.3285 | 137.57x | pass |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.2641 | 2.2735 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.2641 | 59.3399 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2555 | 108.4655 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2555 | 33.2513 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2555 | 36.3285 | 142.21x | pass |  |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.2555 | 2.2735 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.2555 | 59.3399 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0195 | 11.4313 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0195 | 3.5003 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 3.9726 | 203.23x | pass |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0195 | 0.2372 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0195 | 6.3299 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0263 | 11.4313 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0263 | 3.5003 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0263 | 3.9726 | 150.96x | pass |  |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0263 | 0.2372 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0263 | 6.3299 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0031 | 2.8510 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0031 | 0.8893 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0031 | 1.0013 | 321.94x | pass |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0031 | 0.0821 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0031 | 1.6359 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0048 | 2.8510 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0048 | 0.8893 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0048 | 1.0013 | 207.01x | pass |  |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0048 | 0.0821 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0048 | 1.6359 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0167 | 34.2177 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0167 | 10.5340 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0167 | 12.0108 | 717.29x | pass |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0167 | 0.7568 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0167 | 19.5981 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0111 | 34.2177 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0111 | 10.5340 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0111 | 12.0108 | 1,082.83x | pass |  |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0111 | 0.7568 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0111 | 19.5981 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0388 | 103.5073 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0388 | 32.3419 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0388 | 36.2322 | 933.85x | pass |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0388 | 2.2816 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0388 | 60.6444 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0233 | 103.5073 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0233 | 32.3419 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0233 | 36.2322 | 1,557.04x | pass |  |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0233 | 2.2816 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0233 | 60.6444 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0065 | 11.2200 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0065 | 3.4622 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0065 | 3.8952 | 600.78x | pass |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0065 | 0.2334 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0065 | 6.4409 | n/a | fail (user sets differ) |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0066 | 11.2200 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0066 | 3.4622 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0066 | 3.8952 | 587.07x | pass |  |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0066 | 0.2334 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0066 | 6.4409 | n/a | fail (user sets differ) |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0069 | 0.8109 | 118.32x | pass |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0069 | 1.3001 | 189.69x | pass |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0078 | 0.8109 | 104.60x | pass |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0078 | 1.3001 | 167.69x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0373 | 9.7774 | 262.13x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0373 | 15.5811 | 417.72x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0364 | 9.7774 | 268.95x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0364 | 15.5811 | 428.60x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1098 | 30.1138 | 274.34x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1098 | 47.0505 | 428.63x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1015 | 30.1138 | 296.77x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1015 | 47.0505 | 463.68x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0128 | 3.1853 | 249.17x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0128 | 5.0996 | 398.91x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0152 | 3.1853 | 209.94x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0152 | 5.0996 | 336.10x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0071 | 0.7913 | 112.05x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0071 | 1.3195 | 186.83x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0078 | 0.7913 | 101.65x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0078 | 1.3195 | 169.49x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0377 | 9.2355 | 245.16x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0377 | 15.5763 | 413.47x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0341 | 9.2355 | 270.61x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0341 | 15.5763 | 456.39x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0970 | 28.2807 | 291.55x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0970 | 46.9373 | 483.88x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0880 | 28.2807 | 321.42x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0880 | 46.9373 | 533.47x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0124 | 3.0671 | 247.59x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0124 | 5.0839 | 410.40x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0149 | 3.0671 | 205.60x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0149 | 5.0839 | 340.79x | pass |  |
| measures | random_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0187 | 6.6770 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0074 | 6.6770 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2066 | 76.2608 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0363 | 76.2608 | n/a | unverified |  |
| measures | random_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7032 | 200.5112 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1113 | 200.5112 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0802 | 26.1910 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0135 | 26.1910 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0190 | 6.6942 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0071 | 6.6942 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2011 | 75.8905 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0347 | 75.8905 | n/a | unverified |  |
| measures | random_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7006 | 202.7207 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1063 | 202.7207 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0787 | 26.4188 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0132 | 26.4188 | n/a | unverified |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0144 | 2.5796 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0144 | 163.9082 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0131 | 2.5796 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0131 | 163.9082 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0874 | 31.0658 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0874 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0900 | 31.0658 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0900 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2535 | 94.8281 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.2535 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3095 | 94.8281 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.3095 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0313 | 10.3667 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0313 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0299 | 10.3667 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0299 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0147 | 2.6480 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0147 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0133 | 2.6480 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0133 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0971 | 31.1888 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0971 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0903 | 31.1888 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0903 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2792 | 95.0345 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.2792 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3111 | 95.0345 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.3111 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0333 | 10.5154 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0333 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0316 | 10.5154 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0316 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | recency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0091 | 2.1479 | n/a | unverified |  |
| measures | recency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0136 | 2.1479 | n/a | unverified |  |
| measures | recency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0677 | 26.7703 | n/a | unverified |  |
| measures | recency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0652 | 26.7703 | n/a | unverified |  |
| measures | recency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1853 | 84.8418 | n/a | unverified | output row count differs |
| measures | recency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1752 | 84.8418 | n/a | unverified | output row count differs |
| measures | recency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 8.7464 | n/a | unverified |  |
| measures | recency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0276 | 8.7464 | n/a | unverified |  |
| measures | recency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0055 | 2.1284 | n/a | unverified |  |
| measures | recency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0087 | 2.1284 | n/a | unverified |  |
| measures | recency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0254 | 26.5730 | n/a | unverified |  |
| measures | recency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0267 | 26.5730 | n/a | unverified |  |
| measures | recency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0806 | 83.5578 | n/a | unverified | output row count differs |
| measures | recency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0617 | 83.5578 | n/a | unverified | output row count differs |
| measures | recency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 8.9488 | n/a | unverified |  |
| measures | recency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0137 | 8.9488 | n/a | unverified |  |
| measures | regularity | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0191 | 0.9921 | n/a | unverified |  |
| measures | regularity | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0063 | 0.9921 | n/a | unverified |  |
| measures | regularity | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1783 | 11.5200 | n/a | unverified |  |
| measures | regularity | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0417 | 11.5200 | n/a | unverified |  |
| measures | regularity | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.5582 | 36.8788 | n/a | unverified |  |
| measures | regularity | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1186 | 36.8788 | n/a | unverified |  |
| measures | regularity | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0575 | 3.8238 | n/a | unverified |  |
| measures | regularity | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0130 | 3.8238 | n/a | unverified |  |
| measures | regularity | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0196 | 0.9390 | n/a | unverified |  |
| measures | regularity | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0059 | 0.9390 | n/a | unverified |  |
| measures | regularity | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1857 | 11.0902 | n/a | unverified |  |
| measures | regularity | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0412 | 11.0902 | n/a | unverified |  |
| measures | regularity | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.5952 | 34.1697 | n/a | unverified |  |
| measures | regularity | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1149 | 34.1697 | n/a | unverified |  |
| measures | regularity | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0704 | 3.6904 | n/a | unverified |  |
| measures | regularity | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0128 | 3.6904 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0336 | 1.8744 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0146 | 1.8744 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.4733 | 22.5836 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1142 | 22.5836 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.8972 | 68.7807 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3582 | 68.7807 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1278 | 7.6459 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0356 | 7.6459 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0348 | 1.8643 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0138 | 1.8643 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.4896 | 22.4599 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1140 | 22.4599 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.9314 | 68.3719 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3537 | 68.3719 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1435 | 7.4179 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0361 | 7.4179 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0340 | 3.4138 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0144 | 3.4138 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.4713 | 41.3083 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1109 | 41.3083 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 1.9208 | 126.7169 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3624 | 126.7169 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1317 | 13.7379 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0363 | 13.7379 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0349 | 3.4500 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0147 | 3.4500 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.4957 | 41.1454 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1151 | 41.1454 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 1.9679 | 125.5195 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3666 | 125.5195 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1465 | 13.6866 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0359 | 13.6866 | n/a | unverified |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0043 | 3.0614 | 706.54x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0043 | 1.7170 | 396.27x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0064 | 3.0614 | 478.03x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0064 | 1.7170 | 268.10x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0348 | 38.1515 | 1,096.60x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0348 | 20.4594 | 588.07x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0355 | 38.1515 | 1,074.02x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0355 | 20.4594 | 575.96x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1125 | 122.9596 | 1,093.16x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1125 | 63.5928 | 565.37x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1009 | 122.9596 | 1,218.75x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1009 | 63.5928 | 630.32x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0107 | 12.5117 | 1,166.84x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 7.0105 | 653.80x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0134 | 12.5117 | 934.97x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0134 | 7.0105 | 523.88x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0047 | 3.0292 | 648.33x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0047 | 1.7263 | 369.46x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0067 | 3.0292 | 452.67x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0067 | 1.7263 | 257.96x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0334 | 37.8297 | 1,131.48x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0334 | 20.4543 | 611.79x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0332 | 37.8297 | 1,140.45x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0332 | 20.4543 | 616.64x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0944 | 121.4421 | 1,286.30x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0944 | 62.9186 | 666.43x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0860 | 121.4421 | 1,412.15x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0860 | 62.9186 | 731.63x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0100 | 12.2995 | 1,234.13x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0100 | 6.9580 | 698.16x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0139 | 12.2995 | 884.59x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0139 | 6.9580 | 500.42x | pass |  |
| measures | uncorrelated_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0289 | 13.0896 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 13.0896 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2951 | 153.4317 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0538 | 153.4317 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.9856 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1669 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0989 | 52.1221 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0203 | 52.1221 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0295 | 13.3657 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 13.3657 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2961 | 150.4297 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0535 | 150.4297 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.9875 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1671 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0910 | 53.2321 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 53.2321 | n/a | unverified |  |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0090 | 2.2227 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0090 | 0.0309 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0038 | 2.2227 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0038 | 0.0309 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0906 | 25.7542 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0906 | 0.3565 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0189 | 25.7542 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0189 | 0.3565 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2821 | 88.1944 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2821 | 1.1122 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0537 | 88.1944 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0537 | 1.1122 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0284 | 8.5116 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0284 | 0.1202 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0070 | 8.5116 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0070 | 0.1202 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0093 | 1.3273 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0093 | 0.0301 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0037 | 1.3273 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0037 | 0.0301 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0913 | 16.0393 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0913 | 0.3330 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0192 | 16.0393 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0192 | 0.3330 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2824 | 49.3529 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2824 | 1.0054 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0498 | 49.3529 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0498 | 1.0054 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0288 | 5.2982 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0288 | 0.1173 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0067 | 5.2982 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0067 | 0.1173 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_time_unit | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0091 | 0.0344 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0040 | 0.0344 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0535 | 0.4942 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0145 | 0.4942 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1271 | 1.8061 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0348 | 1.8061 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0226 | 0.1462 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0067 | 0.1462 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0090 | 0.0199 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0041 | 0.0199 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0532 | 0.2983 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0141 | 0.2983 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1247 | 1.0800 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0361 | 1.0800 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0266 | 0.0919 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0064 | 0.0919 | n/a | unverified | output row count differs |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0092 | 1.2164 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0092 | 0.4021 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0092 | 0.6540 | 70.89x | pass |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0118 | 1.2164 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0118 | 0.4021 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0118 | 0.6540 | 55.19x | pass |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0557 | 15.5525 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0557 | 4.8609 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0557 | 7.6643 | 137.63x | pass |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0530 | 15.5525 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0530 | 4.8609 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0530 | 7.6643 | 144.65x | pass |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2172 | 50.9823 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2172 | 14.8562 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2172 | 23.7117 | 109.15x | pass |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2038 | 50.9823 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2038 | 14.8562 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2038 | 23.7117 | 116.33x | pass |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0200 | 4.8609 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0200 | 1.5891 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0200 | 2.6002 | 130.21x | pass |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0272 | 4.8609 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0272 | 1.5891 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0272 | 2.6002 | 95.59x | pass |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0047 | 0.6949 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0047 | 0.4044 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0047 | 0.6314 | 134.48x | pass |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0066 | 0.6949 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0066 | 0.4044 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0066 | 0.6314 | 95.01x | pass |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0211 | 8.3124 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0211 | 4.7523 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0211 | 7.5589 | 358.73x | pass |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0214 | 8.3124 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0214 | 4.7523 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0214 | 7.5589 | 353.93x | pass |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0698 | 25.7903 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0698 | 14.6070 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0698 | 22.9592 | 329.15x | pass |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0514 | 25.7903 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0514 | 14.6070 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0514 | 22.9592 | 446.85x | pass |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0089 | 2.7373 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0089 | 1.5517 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0089 | 2.5019 | 280.95x | pass |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0105 | 2.7373 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0105 | 1.5517 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0105 | 2.5019 | 238.05x | pass |  |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0180 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0180 | 0.1813 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0213 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0213 | 0.1813 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0962 | 0.0236 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0962 | 1.8035 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0474 | 0.0236 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0474 | 1.8035 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.3011 | 0.0298 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3011 | 5.5657 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1014 | 0.0298 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1014 | 5.5657 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0375 | 0.0185 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0375 | 0.6065 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0277 | 0.0185 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0277 | 0.6065 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0169 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0169 | 0.1664 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0200 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0200 | 0.1664 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0891 | 0.0240 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0891 | 1.6172 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0365 | 0.0240 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0365 | 1.6172 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.2774 | 0.0304 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2774 | 4.9389 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0701 | 0.0304 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0701 | 4.9389 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0350 | 0.0180 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0350 | 0.5702 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0244 | 0.0180 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0244 | 0.5702 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| preprocessing | cluster | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 15.5404 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.2324 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 1.3488 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.2507 | n/a | n/a | unverified |  |
| preprocessing | cluster | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1082 | 14.6743 | n/a | unverified |  |
| preprocessing | cluster | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0355 | 14.6743 | n/a | unverified |  |
| preprocessing | cluster | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 5.1689 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.7652 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 6.2142 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 1.5903 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.5589 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1753 | n/a | n/a | unverified |  |
| preprocessing | cluster | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0455 | 15.2308 | n/a | unverified |  |
| preprocessing | cluster | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0276 | 15.2308 | n/a | unverified |  |
| preprocessing | cluster | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.2285 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.5455 | n/a | n/a | unverified |  |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3523 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.3523 | 168.3692 | 124.50x | pass | output row count differs |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.5183 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.5183 | 168.3692 | 110.89x | pass | output row count differs |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1811 | 288.0577 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1811 | 15.8243 | 87.37x | pass |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2180 | 288.0577 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2180 | 15.8243 | 72.59x | pass |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0238 | 26.8590 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0238 | 1.5814 | 66.43x | pass |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0301 | 26.8590 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0301 | 1.5814 | 52.62x | pass |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5052 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5052 | 57.7574 | 114.33x | pass |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5647 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5647 | 57.7574 | 102.27x | pass |  |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6751 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6751 | 155.5798 | 230.47x | pass | output row count differs |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6155 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6155 | 155.5798 | 252.78x | pass | output row count differs |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0908 | 263.3489 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0908 | 14.9349 | 164.45x | pass |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1097 | 263.3489 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1097 | 14.9349 | 136.18x | pass |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0170 | 26.8158 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0170 | 1.5112 | 88.70x | pass |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0226 | 26.8158 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0226 | 1.5112 | 66.85x | pass |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2712 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2712 | 54.2012 | 199.84x | pass |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2465 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2465 | 54.2012 | 219.88x | pass |  |
| preprocessing | filter | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.9243 | 243.7622 | 126.68x | pass | output row count differs |
| preprocessing | filter | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.3590 | 243.7622 | 179.36x | pass | output row count differs |
| preprocessing | filter | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2752 | 22.8637 | 83.08x | pass | output row count differs |
| preprocessing | filter | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2486 | 22.8637 | 91.98x | pass | output row count differs |
| preprocessing | filter | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0282 | 2.1278 | 75.54x | pass |  |
| preprocessing | filter | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0268 | 2.1278 | 79.32x | pass |  |
| preprocessing | filter | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7013 | 83.2396 | 118.69x | pass | output row count differs |
| preprocessing | filter | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5034 | 83.2396 | 165.34x | pass | output row count differs |
| preprocessing | filter | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.5819 | 223.4455 | 141.25x | pass | output row count differs |
| preprocessing | filter | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.8435 | 223.4455 | 264.91x | pass | output row count differs |
| preprocessing | filter | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1787 | 21.1727 | 118.46x | pass | output row count differs |
| preprocessing | filter | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1147 | 21.1727 | 184.54x | pass | output row count differs |
| preprocessing | filter | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0242 | 2.0282 | 83.82x | pass |  |
| preprocessing | filter | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 2.0282 | 94.07x | pass |  |
| preprocessing | filter | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5366 | 76.2200 | 142.05x | pass | output row count differs |
| preprocessing | filter | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2727 | 76.2200 | 279.51x | pass | output row count differs |
| preprocessing | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 1.8426 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 1.7035 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2171 | 23.7216 | 109.25x | pass |  |
| preprocessing | interpolate_linear | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1917 | 23.7216 | 123.75x | pass |  |
| preprocessing | interpolate_linear | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0317 | 2.3317 | 73.48x | pass |  |
| preprocessing | interpolate_linear | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0313 | 2.3317 | 74.58x | pass |  |
| preprocessing | interpolate_linear | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.6800 | 88.1447 | 129.62x | pass |  |
| preprocessing | interpolate_linear | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.6120 | 88.1447 | 144.03x | pass |  |
| preprocessing | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 1.1507 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 1.0100 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1536 | 23.8356 | 155.13x | pass |  |
| preprocessing | interpolate_linear | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1382 | 23.8356 | 172.51x | pass |  |
| preprocessing | interpolate_linear | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0212 | 2.3338 | 110.00x | pass |  |
| preprocessing | interpolate_linear | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0201 | 2.3338 | 116.02x | pass |  |
| preprocessing | interpolate_linear | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.4330 | 88.7883 | 205.04x | pass |  |
| preprocessing | interpolate_linear | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.3652 | 88.7883 | 243.12x | pass |  |
| preprocessing | outlier_hampel | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 1.9363 | 141.7321 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 1.4080 | 141.7321 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.8255 | 41.1053 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2604 | 41.1053 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0409 | 6.0809 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0430 | 6.0809 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.7258 | 60.5114 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.5361 | 60.5114 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 1.6902 | 139.6751 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 1.1354 | 139.6751 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2763 | 41.0642 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2101 | 41.0642 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0367 | 6.2108 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0392 | 6.2108 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.6389 | 60.3185 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.4540 | 60.3185 | n/a | unverified | output row count differs |
| preprocessing | segment_angle_change | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1948 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0648 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2514 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2581 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0361 | 257.1006 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0592 | 257.1006 | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4633 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4474 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0638 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9437 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2155 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2220 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0344 | 255.6917 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0529 | 255.6917 | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4403 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3981 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9545 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8274 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1330 | 157.2267 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1509 | 157.2267 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0175 | 15.8966 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0422 | 15.8966 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3300 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3180 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8318 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6910 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1033 | 155.4214 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1084 | 155.4214 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0165 | 15.9042 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0338 | 15.9042 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3004 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2676 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0576 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9104 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1741 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1969 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0242 | 53.1479 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0481 | 53.1479 | n/a | unverified |  |
| preprocessing | segment_speed | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3746 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3665 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9322 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7702 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1463 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1459 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0233 | 53.1418 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0424 | 53.1418 | n/a | unverified |  |
| preprocessing | segment_speed | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3331 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3331 | n/a | n/a | unverified |  |
| preprocessing | segment_stop | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1082 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0047 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1964 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2110 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0273 | 183.3370 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0528 | 183.3370 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4005 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3799 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9731 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8676 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1654 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1645 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0244 | 184.9333 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0449 | 184.9333 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3578 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3338 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_temporal | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 1.2553 | 230.2578 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.9803 | 230.2578 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1754 | 24.4667 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1765 | 24.4667 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0237 | 2.9037 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0476 | 2.9037 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4498 | 79.8478 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3767 | 79.8478 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 1.1008 | 210.5111 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.8781 | 210.5111 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1392 | 23.5817 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1264 | 23.5817 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0210 | 2.8669 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0385 | 2.8669 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3925 | 73.1115 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3177 | 73.1115 | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2027 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6110 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1859 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2323 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0253 | 226.5954 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0499 | 226.5954 | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4201 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.5409 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9747 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3371 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1311 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1764 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0217 | 226.9872 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0427 | 226.9872 | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3451 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4505 | n/a | n/a | unverified |  |
| preprocessing | simplify_douglas_peucker | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6321 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.5085 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3536 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3594 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0550 | 295.4587 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0757 | 295.4587 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6774 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6480 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.4959 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3919 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3122 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3272 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0529 | 295.1480 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0693 | 295.1480 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6390 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6179 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_max_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9547 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.8458 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5543 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5734 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0561 | 61.8766 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0790 | 61.8766 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0723 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0528 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9275 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.8711 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5343 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5350 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0535 | 61.3634 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0720 | 61.3634 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1197 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0786 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1983 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0713 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2011 | 269.6683 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2037 | 269.6683 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0275 | 27.2626 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0500 | 27.2626 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4404 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3935 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0624 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9025 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1764 | 263.8975 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1726 | 263.8975 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0247 | 26.9615 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0423 | 26.9615 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3952 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3517 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9964 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9469 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1418 | 96.5028 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1569 | 96.5028 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0206 | 10.4132 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0432 | 10.4132 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3422 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3454 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8807 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7727 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1130 | 95.8682 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1174 | 95.8682 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0187 | 10.4093 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0378 | 10.4093 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3138 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2986 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3134 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2054 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2379 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2434 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0369 | 212.6181 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0580 | 212.6181 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.5083 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4966 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2214 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1173 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2136 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2128 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0344 | 212.9661 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0520 | 212.9661 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4686 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4362 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.8775 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.8311 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4114 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3801 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0423 | 241.0913 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0459 | 241.0913 | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0218 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9934 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6206 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.5839 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2983 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2753 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0334 | 241.7635 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0293 | 241.7635 | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6351 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6064 | n/a | n/a | unverified |  |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2384 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.2384 | 195.5232 | 157.88x | pass | output row count differs |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2214 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.2214 | 195.5232 | 160.08x | pass | output row count differs |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1698 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1698 | 20.1476 | 118.69x | pass | output row count differs |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1661 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1661 | 20.1476 | 121.32x | pass | output row count differs |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0277 | 175.7041 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0277 | 2.0424 | 73.78x | pass |  |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0272 | 175.7041 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0272 | 2.0424 | 75.16x | pass |  |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4634 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4634 | 65.3818 | 141.10x | pass | output row count differs |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4362 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4362 | 65.3818 | 149.88x | pass | output row count differs |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7700 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7700 | 180.8722 | 234.89x | pass | output row count differs |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7847 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7847 | 180.8722 | 230.49x | pass | output row count differs |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1416 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1416 | 19.3779 | 136.87x | pass | output row count differs |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1391 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1391 | 19.3779 | 139.30x | pass | output row count differs |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0210 | 173.6096 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0210 | 1.9639 | 93.49x | pass |  |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0236 | 173.6096 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0236 | 1.9639 | 83.08x | pass |  |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3158 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3158 | 62.3570 | 197.48x | pass | output row count differs |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3026 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3026 | 62.3570 | 206.10x | pass | output row count differs |

</details>

## Setup

- Intel(R) Xeon(R) Silver 4316 CPU @ 2.30GHz, 40 logical cores, governor `schedutil`.
- Libraries include fastmob 0.3.4, humobi 0.1.17, movingpandas 0.22.4, ptrail 1.0, skmob 1.3.1, trackintel 1.4.2, tracktable 1.7.3, transbigdata 0.5.3.
- Exported with harness commit `70bbfa2+dirty`.
- [Methodology](../METHODOLOGY.md)
- Case, comparison, and iteration CSVs are in the host directories.
