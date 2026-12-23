# Benchmark results

Each exact comparison uses the largest rung per operation where both subjects completed and V0 passed.

| Host | Code | Fastmob environment | Backend | Library environment | Mode | Order | Threads | Cases | Fastmob wins | Geomean speedup | Speedup range | Cold memory ratio | Steady memory ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | humobi-0.1.17+fd7f3796 | default | indexed | 1 | 4 | 4 | 147.31x | 51.90x–353.88x | 4.70x | 4.93x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | ptrail-1.0+0c631600 | default | indexed | 1 | 2 | 2 | 189.03x | 68.72x–519.91x | 2.46x | 2.54x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | default | indexed | 1 | 3 | 3 | 63.59x | 12.36x–653.30x | 3.16x | 3.62x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + reduction | indexed | 1 | 2 | 2 | 705.98x | 635.61x–784.13x | 4.30x | 5.19x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + workaround | indexed | 1 | 1 | 1 | 1,189.03x | 1,189.03x–1,189.03x | 2.78x | 3.23x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | scikit-mobility-1.3.1+84237334 | default | indexed | 1 | 11 | 11 | 84.08x | 31.34x–185.72x | 3.20x | 3.20x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | transbigdata-0.5.3+b6de8cb6 | default | indexed | 1 | 1 | 1 | 5.47x | 5.47x–5.47x | 3.07x | 4.84x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | humobi-0.1.17+fd7f3796 | default | indexed | 1 | 4 | 4 | 144.52x | 51.46x–344.50x | 2.72x | 2.82x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | ptrail-1.0+0c631600 | default | indexed | 1 | 2 | 2 | 208.91x | 66.13x–659.97x | 1.77x | 1.76x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | default | indexed | 1 | 3 | 3 | 63.26x | 11.35x–650.85x | 2.04x | 2.80x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + reduction | indexed | 1 | 2 | 2 | 706.35x | 706.27x–706.43x | 2.93x | 3.24x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + workaround | indexed | 1 | 1 | 1 | 1,061.16x | 1,061.16x–1,061.16x | 2.01x | 2.54x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | scikit-mobility-1.3.1+84237334 | default | indexed | 1 | 11 | 11 | 78.39x | 25.85x–180.80x | 1.79x | 1.89x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | transbigdata-0.5.3+b6de8cb6 | default | indexed | 1 | 1 | 1 | 4.79x | 4.79x–4.79x | 1.59x | 2.47x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | humobi-0.1.17+fd7f3796 | default | presorted | 1 | 4 | 4 | 305.42x | 168.71x–549.42x | 9.78x | 13.12x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | ptrail-1.0+0c631600 | default | presorted | 1 | 2 | 2 | 475.39x | 157.31x–1,436.65x | 5.48x | 9.56x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | default | presorted | 1 | 3 | 3 | 152.24x | 31.08x–1,296.18x | 4.20x | 6.20x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + reduction | presorted | 1 | 2 | 2 | 1,417.80x | 1,388.40x–1,447.82x | 17.87x | 59.60x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + workaround | presorted | 1 | 1 | 1 | 5,342.82x | 5,342.82x–5,342.82x | 5.50x | 7.09x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | scikit-mobility-1.3.1+84237334 | default | presorted | 1 | 14 | 14 | 183.08x | 88.99x–469.03x | 6.92x | 8.85x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | transbigdata-0.5.3+b6de8cb6 | default | presorted | 1 | 1 | 1 | 7.18x | 7.18x–7.18x | 7.54x | 9.38x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | humobi-0.1.17+fd7f3796 | default | presorted | 1 | 4 | 4 | 367.61x | 182.05x–817.28x | 3.47x | 3.91x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | ptrail-1.0+0c631600 | default | presorted | 1 | 2 | 2 | 540.20x | 164.11x–1,778.16x | 2.57x | 3.21x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | default | presorted | 1 | 3 | 3 | 159.53x | 35.10x–1,321.16x | 2.28x | 3.58x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + reduction | presorted | 1 | 2 | 2 | 1,567.41x | 1,541.16x–1,594.11x | 4.62x | 6.10x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + workaround | presorted | 1 | 1 | 1 | 3,807.71x | 3,807.71x–3,807.71x | 2.68x | 6.13x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | scikit-mobility-1.3.1+84237334 | default | presorted | 1 | 14 | 14 | 196.40x | 77.17x–460.57x | 2.37x | 2.62x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | transbigdata-0.5.3+b6de8cb6 | default | presorted | 1 | 1 | 1 | 8.03x | 8.03x–8.03x | 1.94x | 2.46x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | humobi-0.1.17+fd7f3796 | default | indexed | default | 4 | 4 | 366.95x | 104.11x–1,093.16x | 4.38x | 4.36x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | ptrail-1.0+0c631600 | default | indexed | default | 2 | 2 | 428.06x | 129.62x–1,413.59x | 2.27x | 2.32x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | default | indexed | default | 3 | 3 | 205.84x | 39.62x–2,155.67x | 2.68x | 3.37x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + reduction | indexed | default | 2 | 2 | 2,550.37x | 2,511.58x–2,589.76x | 4.30x | 4.20x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + workaround | indexed | default | 1 | 1 | 3,224.03x | 3,224.03x–3,224.03x | 2.73x | 2.96x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | scikit-mobility-1.3.1+84237334 | default | indexed | default | 11 | 11 | 218.62x | 109.15x–565.37x | 2.52x | 2.46x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | transbigdata-0.5.3+b6de8cb6 | default | indexed | default | 1 | 1 | 19.48x | 19.48x–19.48x | 2.71x | 4.43x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | humobi-0.1.17+fd7f3796 | default | indexed | default | 4 | 4 | 397.28x | 109.90x–1,218.75x | 2.48x | 2.69x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | ptrail-1.0+0c631600 | default | indexed | default | 2 | 2 | 524.09x | 144.03x–1,907.10x | 1.57x | 1.62x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | default | indexed | default | 3 | 3 | 259.58x | 56.10x–2,647.06x | 1.82x | 2.48x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + reduction | indexed | default | 2 | 2 | 3,706.95x | 3,590.46x–3,827.22x | 2.50x | 3.10x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + workaround | indexed | default | 1 | 1 | 3,388.42x | 3,388.42x–3,388.42x | 1.77x | 2.57x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | scikit-mobility-1.3.1+84237334 | default | indexed | default | 11 | 11 | 241.69x | 110.89x–630.32x | 1.56x | 1.69x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | transbigdata-0.5.3+b6de8cb6 | default | indexed | default | 1 | 1 | 23.22x | 23.22x–23.22x | 1.48x | 2.39x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | humobi-0.1.17+fd7f3796 | default | presorted | default | 4 | 4 | 779.77x | 291.55x–1,789.16x | 9.79x | 12.72x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | ptrail-1.0+0c631600 | default | presorted | default | 2 | 2 | 1,054.74x | 205.04x–5,425.65x | 4.75x | 11.04x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | default | presorted | default | 3 | 3 | 317.92x | 49.17x–5,546.42x | 3.57x | 5.55x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + reduction | presorted | default | 2 | 2 | 6,148.32x | 4,782.58x–7,904.08x | 16.20x | 68.65x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | pymove-3.0.1+eddae2ce | library + workaround | presorted | default | 1 | 1 | 8,062.60x | 8,062.60x–8,062.60x | 5.66x | 7.55x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | scikit-mobility-1.3.1+84237334 | default | presorted | default | 14 | 14 | 497.77x | 141.25x–1,333.80x | 6.47x | 7.43x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | pandas | transbigdata-0.5.3+b6de8cb6 | default | presorted | default | 1 | 1 | 37.37x | 37.37x–37.37x | 8.09x | 8.83x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | humobi-0.1.17+fd7f3796 | default | presorted | default | 4 | 4 | 908.11x | 321.42x–2,144.72x | 3.38x | 3.85x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | ptrail-1.0+0c631600 | default | presorted | default | 2 | 2 | 1,276.32x | 243.12x–6,700.31x | 2.36x | 3.11x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | default | presorted | default | 3 | 3 | 506.23x | 92.22x–9,918.95x | 2.15x | 3.09x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + reduction | presorted | default | 2 | 2 | 10,047.60x | 8,973.26x–11,250.56x | 4.46x | 6.03x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | pymove-3.0.1+eddae2ce | library + workaround | presorted | default | 1 | 1 | 7,954.82x | 7,954.82x–7,954.82x | 2.58x | 6.25x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | scikit-mobility-1.3.1+84237334 | default | presorted | default | 14 | 14 | 706.77x | 230.49x–1,800.96x | 2.26x | 2.46x |
| py312_intel_xeon_silver_4316_40c | a5ac35364e7a | fastmob-0.3.4+7462b9da | polars | transbigdata-0.5.3+b6de8cb6 | default | presorted | default | 1 | 1 | 71.05x | 71.05x–71.05x | 1.96x | 2.36x |

Ratios divide the comparison library's mean seconds or memory delta by fastmob's. Memory uses the largest rung with positive readings for each mode.

![Fastmob pandas geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · indexed · threads 1 · a5ac35364e7a](speedup_8b78ec67d93f.svg)

![Fastmob polars geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · indexed · threads 1 · a5ac35364e7a](speedup_cb742e7ed348.svg)

![Fastmob pandas geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · presorted · threads 1 · a5ac35364e7a](speedup_8c9367250ca4.svg)

![Fastmob polars geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · presorted · threads 1 · a5ac35364e7a](speedup_be512514c57b.svg)

![Fastmob pandas geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · indexed · threads default · a5ac35364e7a](speedup_be249f418978.svg)

![Fastmob polars geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · indexed · threads default · a5ac35364e7a](speedup_b96d6183f9f5.svg)

![Fastmob pandas geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · presorted · threads default · a5ac35364e7a](speedup_3a8212ea98b9.svg)

![Fastmob polars geometric-mean speedup, py312_intel_xeon_silver_4316_40c · fastmob-0.3.4+7462b9da · presorted · threads default · a5ac35364e7a](speedup_5772b200f097.svg)

## Timeouts and larger-rung skips

| Host | Operation | Rung | Order | Threads | Fastmob | Library | Phase | Subject | Status | Timeout rung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | speed | library | timeout | g182 |
| py312_intel_xeon_silver_4316_40c | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |
| py312_intel_xeon_silver_4316_40c | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | speed | library | timeout | b51406 |

1872 comparison rows were excluded from exact ratios by correctness or equivalence checks.

<details><summary>Comparison details</summary>

| Suite | Operation | Rung | Order | Threads | Fastmob | Library | Status | Fastmob s | Library s | Speedup | Correctness | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0255 | 11.7428 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0255 | 0.5230 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0255 | 2.1640 | 84.98x | pass | threads1_reused |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0255 | 1.1965 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0255 | 1.6241 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0227 | 11.7428 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0227 | 0.5230 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0227 | 2.1640 | 95.28x | pass | threads1_reused |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0227 | 1.1965 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0227 | 1.6241 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0083 | 12.1546 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0083 | 0.4316 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0083 | 2.1640 | 259.50x | pass |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0083 | 1.2236 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0083 | 1.6241 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0105 | 12.1546 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0105 | 0.4316 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0105 | 2.1640 | 206.50x | pass |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0105 | 1.2236 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0105 | 1.6241 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2519 | 142.8398 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2519 | 19.0620 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.2519 | 160.1017 | 635.61x | pass | threads1_reused |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2519 | 14.2846 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.2519 | 19.1680 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2266 | 142.8398 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2266 | 19.0620 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2266 | 160.1017 | 706.43x | pass | threads1_reused |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2266 | 14.2846 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.2266 | 19.1680 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0637 | 151.4595 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0637 | 18.9184 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0637 | 160.1017 | 2,511.58x | pass |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0637 | 15.0042 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0637 | 19.1680 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0446 | 151.4595 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0446 | 18.9184 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0446 | 160.1017 | 3,590.46x | pass |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0446 | 15.0042 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0446 | 19.1680 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6473 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.6473 | 182.6479 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.6473 | n/a | n/a | pass | threads1_reused |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6473 | 43.3342 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.6473 | 58.6591 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6957 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.6957 | 182.6479 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.6957 | n/a | n/a | pass | threads1_reused |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6957 | 43.3342 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.6957 | 58.6591 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1757 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1757 | 180.6858 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.1757 | n/a | n/a | pass |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1757 | 45.4845 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1757 | 58.6591 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1632 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1632 | 180.6858 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.1632 | n/a | n/a | pass |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1632 | 45.4845 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1632 | 58.6591 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0812 | 45.5541 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0812 | 2.6827 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0812 | 20.7898 | 256.06x | pass | threads1_reused |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0812 | 4.6956 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0812 | 6.2252 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0601 | 45.5541 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0601 | 2.6827 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0601 | 20.7898 | 345.98x | pass | threads1_reused |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0601 | 4.6956 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0601 | 6.2252 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0179 | 47.8341 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0179 | 2.4483 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0179 | 20.7898 | 1,164.68x | pass |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0179 | 4.8253 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0179 | 6.2252 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0194 | 47.8341 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0194 | 2.4483 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0194 | 20.7898 | 1,070.66x | pass |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0194 | 4.8253 | n/a | fail (value differs at ["20862"]) |  |
| measures | distance_straight_line | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0194 | 6.2252 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0097 | 11.7164 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0097 | 0.6313 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0097 | 2.1086 | 218.10x | pass | threads1_reused |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0097 | 1.1732 | 121.35x | pass |  |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0097 | 1.5923 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0104 | 11.7164 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0104 | 0.6313 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0104 | 2.1086 | 203.22x | pass | threads1_reused |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0104 | 1.1732 | 113.07x | pass |  |
| measures | distance_straight_line | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0104 | 1.5923 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0045 | 12.1324 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0045 | 0.4323 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0045 | 2.1086 | 473.37x | pass |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0045 | 1.2355 | 277.37x | pass |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0045 | 1.5923 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0054 | 12.1324 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0054 | 0.4323 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0054 | 2.1086 | 387.48x | pass |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 1.2355 | 227.04x | pass |  |
| measures | distance_straight_line | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0054 | 1.5923 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1116 | 142.1823 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1116 | 18.2336 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1116 | 155.0062 | 1,388.40x | pass | threads1_reused |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1116 | 13.8464 | 124.02x | pass |  |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1116 | 19.0531 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1006 | 142.1823 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1006 | 18.2336 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1006 | 155.0062 | 1,541.16x | pass | threads1_reused |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1006 | 13.8464 | 137.67x | pass |  |
| measures | distance_straight_line | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1006 | 19.0531 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0324 | 149.7499 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0324 | 18.5085 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0324 | 155.0062 | 4,782.58x | pass |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0324 | 14.6455 | 451.87x | pass |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0324 | 19.0531 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0173 | 149.7499 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0173 | 18.5085 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0173 | 155.0062 | 8,973.26x | pass |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0173 | 14.6455 | 847.82x | pass |  |
| measures | distance_straight_line | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0173 | 19.0531 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2744 | n/a | n/a | fail (user sets differ) | not_single_threaded |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2744 | 182.3190 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.2744 | n/a | n/a | pass | threads1_reused, not_single_threaded |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2744 | 42.5508 | 155.09x | pass | not_single_threaded |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.2744 | 57.9228 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused, not_single_threaded |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1991 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1991 | 182.3190 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.1991 | n/a | n/a | pass | threads1_reused |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1991 | 42.5508 | 213.67x | pass |  |
| measures | distance_straight_line | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1991 | 57.9228 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0595 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0595 | 184.6557 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.0595 | n/a | n/a | pass |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0595 | 44.5272 | 747.85x | pass |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0595 | 57.9228 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0401 | n/a | n/a | fail (user sets differ) |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0401 | 184.6557 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.0401 | n/a | n/a | pass |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0401 | 44.5272 | 1,111.18x | pass |  |
| measures | distance_straight_line | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0401 | 57.9228 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0365 | 45.4019 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0365 | 2.9036 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0365 | 19.6186 | 537.24x | pass | threads1_reused |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0365 | 4.6270 | 126.71x | pass |  |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0365 | 6.1427 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0337 | 45.4019 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0337 | 2.9036 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs, not_single_threaded |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0337 | 19.6186 | 582.11x | pass | threads1_reused |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0337 | 4.6270 | 137.29x | pass |  |
| measures | distance_straight_line | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0337 | 6.1427 | n/a | not equivalent (End-to-end distance instead of cumulative path length) | threads1_reused |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0087 | 47.1440 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0087 | 2.4618 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0087 | 19.6186 | 2,252.27x | pass |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0087 | 4.7994 | 550.99x | pass |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0087 | 6.1427 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0091 | 47.1440 | n/a | fail (user sets differ) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0091 | 2.4618 | n/a | not equivalent (Distance from start instead of cumulative path length) | output row count differs |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0091 | 19.6186 | 2,147.03x | pass |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0091 | 4.7994 | 525.24x | pass |  |
| measures | distance_straight_line | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0091 | 6.1427 | n/a | not equivalent (End-to-end distance instead of cumulative path length) |  |
| measures | frequency_rank | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0126 | 2.8672 | n/a | unverified |  |
| measures | frequency_rank | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0144 | 2.8672 | n/a | unverified |  |
| measures | frequency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0074 | 2.9053 | n/a | unverified |  |
| measures | frequency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0096 | 2.9053 | n/a | unverified |  |
| measures | frequency_rank | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1918 | 34.8598 | n/a | unverified |  |
| measures | frequency_rank | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1827 | 34.8598 | n/a | unverified |  |
| measures | frequency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0639 | 36.4707 | n/a | unverified |  |
| measures | frequency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0621 | 36.4707 | n/a | unverified |  |
| measures | frequency_rank | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4434 | 109.8258 | n/a | unverified | output row count differs |
| measures | frequency_rank | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4219 | 109.8258 | n/a | unverified | output row count differs |
| measures | frequency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1984 | 112.3302 | n/a | unverified | output row count differs |
| measures | frequency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1902 | 112.3302 | n/a | unverified | output row count differs |
| measures | frequency_rank | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0421 | 11.4953 | n/a | unverified |  |
| measures | frequency_rank | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0468 | 11.4953 | n/a | unverified |  |
| measures | frequency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0172 | 11.9336 | n/a | unverified |  |
| measures | frequency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0229 | 11.9336 | n/a | unverified |  |
| measures | frequency_rank | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 2.8496 | n/a | unverified |  |
| measures | frequency_rank | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 2.8496 | n/a | unverified |  |
| measures | frequency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0043 | 2.9097 | n/a | unverified |  |
| measures | frequency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0057 | 2.9097 | n/a | unverified |  |
| measures | frequency_rank | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0904 | 34.5055 | n/a | unverified |  |
| measures | frequency_rank | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0837 | 34.5055 | n/a | unverified |  |
| measures | frequency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0203 | 36.4964 | n/a | unverified |  |
| measures | frequency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 36.4964 | n/a | unverified |  |
| measures | frequency_rank | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1640 | 107.1565 | n/a | unverified | output row count differs, not_single_threaded |
| measures | frequency_rank | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1798 | 107.1565 | n/a | unverified | output row count differs |
| measures | frequency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0622 | 111.6688 | n/a | unverified | output row count differs |
| measures | frequency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0529 | 111.6688 | n/a | unverified | output row count differs |
| measures | frequency_rank | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0308 | 11.4081 | n/a | unverified |  |
| measures | frequency_rank | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0345 | 11.4081 | n/a | unverified |  |
| measures | frequency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0085 | 11.7892 | n/a | unverified |  |
| measures | frequency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 11.7892 | n/a | unverified |  |
| measures | home_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0247 | 2.1716 | 87.81x | pass |  |
| measures | home_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0247 | 0.0943 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0242 | 2.1716 | 89.76x | pass |  |
| measures | home_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0242 | 0.0943 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0113 | 2.2093 | 195.35x | pass |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0113 | 0.0978 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0143 | 2.2093 | 154.53x | pass |  |
| measures | home_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0143 | 0.0978 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2002 | 25.4198 | 126.97x | pass |  |
| measures | home_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2002 | 0.9682 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1912 | 25.4198 | 132.97x | pass |  |
| measures | home_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1912 | 0.9682 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0778 | 26.6261 | 342.09x | pass |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0778 | 1.0284 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0544 | 26.6261 | 489.39x | pass |  |
| measures | home_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0544 | 1.0284 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4624 | 78.0540 | 168.81x | pass | not_single_threaded |
| measures | home_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.4624 | 3.2679 | n/a | not equivalent (Stay-duration grid method) | not_single_threaded |
| measures | home_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5949 | 78.0540 | 131.20x | pass |  |
| measures | home_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.5949 | 3.2679 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2757 | 81.1968 | 294.49x | pass |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2757 | 3.4270 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1962 | 81.1968 | 413.94x | pass |  |
| measures | home_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1962 | 3.4270 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0501 | 8.5792 | 171.40x | pass |  |
| measures | home_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0501 | 0.3150 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0646 | 8.5792 | 132.85x | pass |  |
| measures | home_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0646 | 0.3150 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0251 | 8.7932 | 349.87x | pass |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0251 | 0.3333 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0251 | 8.7932 | 350.96x | pass |  |
| measures | home_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0251 | 0.3333 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0183 | 2.1321 | 116.49x | pass |  |
| measures | home_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0183 | 0.0861 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0145 | 2.1321 | 146.89x | pass |  |
| measures | home_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0145 | 0.0861 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0085 | 2.2436 | 265.16x | pass |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0085 | 0.0867 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 2.2436 | 204.92x | pass |  |
| measures | home_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0109 | 0.0867 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1148 | 25.6487 | 223.40x | pass |  |
| measures | home_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1148 | 0.8436 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1234 | 25.6487 | 207.86x | pass |  |
| measures | home_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1234 | 0.8436 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0415 | 26.3144 | 634.52x | pass |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0415 | 0.8905 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0218 | 26.3144 | 1,206.98x | pass |  |
| measures | home_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0218 | 0.8905 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2057 | 78.6921 | 382.62x | pass | not_single_threaded |
| measures | home_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2057 | 2.8583 | n/a | not equivalent (Stay-duration grid method) | not_single_threaded |
| measures | home_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2140 | 78.6921 | 367.76x | pass |  |
| measures | home_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2140 | 2.8583 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1128 | 79.5670 | 705.63x | pass |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1128 | 2.9820 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0442 | 79.5670 | 1,800.96x | pass |  |
| measures | home_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0442 | 2.9820 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0328 | 8.6029 | 262.46x | pass |  |
| measures | home_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0328 | 0.2817 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0386 | 8.6029 | 222.71x | pass |  |
| measures | home_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0386 | 0.2817 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0147 | 8.8200 | 598.96x | pass |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0147 | 0.2915 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0137 | 8.8200 | 643.45x | pass |  |
| measures | home_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0137 | 0.2915 | n/a | not equivalent (Stay-duration grid method) |  |
| measures | homes_per_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0225 | 2.1403 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0080 | 2.1403 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0115 | 2.2176 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0053 | 2.2176 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0849 | 25.5225 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0687 | 25.5225 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0393 | 26.6738 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0229 | 26.6738 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2105 | 78.6858 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1657 | 78.6858 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1261 | 80.4213 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0566 | 80.4213 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0364 | 8.5425 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0253 | 8.5425 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 8.8809 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 8.8809 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0153 | 2.1364 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0078 | 2.1364 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0129 | 2.1890 | n/a | unverified | output row count differs |
| measures | homes_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0055 | 2.1890 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0896 | 25.9267 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0690 | 25.9267 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0490 | 26.3327 | n/a | unverified | output row count differs |
| measures | homes_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 26.3327 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2105 | 77.8176 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1580 | 77.8176 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1267 | 81.2655 | n/a | unverified | output row count differs |
| measures | homes_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0562 | 81.2655 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0409 | 8.5062 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0251 | 8.5062 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0232 | 8.8306 | n/a | unverified | output row count differs |
| measures | homes_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0105 | 8.8306 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0241 | 1.7752 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0331 | 1.7752 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 1.8413 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0172 | 1.8413 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1933 | 22.4463 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2647 | 22.4463 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0780 | 23.2390 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0757 | 23.2390 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.9245 | 71.1426 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6742 | 71.1426 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2434 | 73.9139 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2135 | 73.9139 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1113 | 7.3463 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0897 | 7.3463 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0285 | 7.6211 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0333 | 7.6211 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0122 | 1.7883 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0126 | 1.7883 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0064 | 1.8948 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0129 | 1.8948 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1188 | 22.2274 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1059 | 22.2274 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0390 | 23.4086 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0389 | 23.4086 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2584 | 70.3107 | n/a | unverified | output row count differs, not_single_threaded |
| measures | individual_mobility_network | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2104 | 70.3107 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1167 | 73.4326 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0901 | 73.4326 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0409 | 7.3110 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0423 | 7.3110 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0144 | 7.5289 | n/a | unverified | output row count differs |
| measures | individual_mobility_network | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0193 | 7.5289 | n/a | unverified | output row count differs |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0339 | 2.1265 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0339 | 11.5518 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0339 | 0.5537 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0339 | 2.0477 | 60.41x | pass | threads1_reused |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0339 | 1.1895 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0339 | 0.0065 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0339 | 2.3077 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0339 | 0.0499 | 1.47x | pass | output row count differs |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0337 | 2.1265 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0337 | 11.5518 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0337 | 0.5537 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0337 | 2.0477 | 60.73x | pass | threads1_reused |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0337 | 1.1895 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0337 | 0.0065 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0337 | 2.3077 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0337 | 0.0499 | 1.48x | pass | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0086 | 2.1453 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0086 | 12.1413 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0086 | 0.4243 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0086 | 2.0477 | 237.11x | pass |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 1.2178 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0086 | 0.0070 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0086 | 2.3077 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0086 | 0.0515 | 5.97x | pass | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0109 | 2.1453 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0109 | 12.1413 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0109 | 0.4243 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0109 | 2.0477 | 187.90x | pass |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 1.2178 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0109 | 0.0070 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0109 | 2.3077 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0109 | 0.0515 | 4.73x | pass | output row count differs |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2391 | 24.0065 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2391 | 144.4678 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2391 | 19.0938 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.2391 | 156.2242 | 653.30x | pass | threads1_reused |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2391 | 14.1032 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.2391 | 0.8944 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.2391 | 28.0590 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2391 | 0.6928 | 2.90x | pass | output row count differs |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2400 | 24.0065 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2400 | 144.4678 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2400 | 19.0938 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2400 | 156.2242 | 650.85x | pass | threads1_reused |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2400 | 14.1032 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.2400 | 0.8944 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.2400 | 28.0590 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2400 | 0.6928 | 2.89x | pass | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0725 | 25.2045 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0725 | 149.5486 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0725 | 18.7740 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0725 | 156.2242 | 2,155.67x | pass |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0725 | 14.6359 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0725 | 0.9477 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0725 | 28.0590 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0725 | 0.7406 | 10.22x | pass | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0590 | 25.2045 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0590 | 149.5486 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0590 | 18.7740 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0590 | 156.2242 | 2,647.06x | pass |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0590 | 14.6359 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0590 | 0.9477 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0590 | 28.0590 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0590 | 0.7406 | 12.55x | pass | output row count differs |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.6391 | 83.1583 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6391 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.6391 | 179.1798 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.6391 | n/a | n/a | pass | threads1_reused |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6391 | 43.4776 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.6391 | 8.1598 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.6391 | 86.5675 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.6391 | 3.4950 | 5.47x | pass | output row count differs |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.7300 | 83.1583 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.7300 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.7300 | 179.1798 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.7300 | n/a | n/a | pass | threads1_reused |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7300 | 43.4776 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.7300 | 8.1598 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.7300 | 86.5675 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.7300 | 3.4950 | 4.79x | pass | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1876 | 85.9230 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1876 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1876 | 188.7531 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.1876 | n/a | n/a | pass |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1876 | 44.6207 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.1876 | 8.7695 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1876 | 86.5675 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1876 | 3.6545 | 19.48x | pass | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1574 | 85.9230 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1574 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1574 | 188.7531 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.1574 | n/a | n/a | pass |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1574 | 44.6207 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1574 | 8.7695 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1574 | 86.5675 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1574 | 3.6545 | 23.22x | pass | output row count differs |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0667 | 8.0830 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0667 | 45.2767 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0667 | 2.7795 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0667 | 20.5513 | 308.03x | pass | threads1_reused |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0667 | 4.7396 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0667 | 0.0585 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0667 | 8.7424 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0667 | 0.2014 | 3.02x | pass | output row count differs |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0915 | 8.0830 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0915 | 45.2767 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0915 | 2.7795 | n/a | fail (value differs at ["49662"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0915 | 20.5513 | 224.65x | pass | threads1_reused |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0915 | 4.7396 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0915 | 0.0585 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0915 | 8.7424 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0915 | 0.2014 | 2.20x | pass | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0204 | 8.3246 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0204 | 46.9439 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0204 | 2.4325 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0204 | 20.5513 | 1,006.69x | pass |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0204 | 4.8410 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0204 | 0.0619 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0204 | 8.7424 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0204 | 0.2111 | 10.34x | pass | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0240 | 8.3246 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0240 | 46.9439 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0240 | 2.4325 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0240 | 20.5513 | 856.33x | pass |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0240 | 4.8410 | n/a | fail (value differs at ["20862"]) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0240 | 0.0619 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0240 | 8.7424 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0240 | 0.2111 | 8.79x | pass | output row count differs |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0195 | 1.2895 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0195 | 11.6302 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0195 | 0.4789 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0195 | 2.0564 | 105.48x | pass | threads1_reused |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 1.1912 | 61.10x | pass |  |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0195 | 0.0067 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0195 | 2.3289 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0195 | 0.0496 | 2.55x | pass | output row count differs |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0195 | 1.2895 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0195 | 11.6302 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0195 | 0.4789 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0195 | 2.0564 | 105.69x | pass | threads1_reused |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 1.1912 | 61.23x | pass |  |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0195 | 0.0067 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0195 | 2.3289 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0195 | 0.0496 | 2.55x | pass | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0049 | 1.3015 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0049 | 12.1999 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0049 | 0.4304 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0049 | 2.0564 | 421.37x | pass |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0049 | 1.2203 | 250.04x | pass |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0049 | 0.0071 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0049 | 2.3289 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0049 | 0.0330 | 6.76x | pass | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0058 | 1.3015 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0058 | 12.1999 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0058 | 0.4304 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0058 | 2.0564 | 354.40x | pass |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0058 | 1.2203 | 210.31x | pass |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0058 | 0.0071 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0058 | 2.3289 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0058 | 0.0330 | 5.68x | pass | output row count differs |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1165 | 14.9514 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1165 | 144.4579 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1165 | 18.3194 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1165 | 150.9735 | 1,296.18x | pass | threads1_reused |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1165 | 14.0159 | 120.33x | pass |  |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.1165 | 0.8623 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1165 | 27.3385 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1165 | 0.4377 | 3.76x | pass | output row count differs |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1143 | 14.9514 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1143 | 144.4579 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1143 | 18.3194 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1143 | 150.9735 | 1,321.16x | pass | threads1_reused |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1143 | 14.0159 | 122.65x | pass |  |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1143 | 0.8623 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1143 | 27.3385 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1143 | 0.4377 | 3.83x | pass | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0272 | 15.5088 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0272 | 149.6266 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0272 | 18.3310 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0272 | 150.9735 | 5,546.42x | pass |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0272 | 14.4926 | 532.42x | pass |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0272 | 0.9267 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0272 | 27.3385 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0272 | 0.4606 | 16.92x | pass | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0152 | 15.5088 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0152 | 149.6266 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0152 | 18.3310 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0152 | 150.9735 | 9,918.95x | pass |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0152 | 14.4926 | 952.16x | pass |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0152 | 0.9267 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0152 | 27.3385 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0152 | 0.4606 | 30.26x | pass | output row count differs |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3262 | 46.1338 | n/a | not equivalent (Planar distances in degrees) | output row count differs, not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3262 | n/a | n/a | fail (user sets differ) | not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.3262 | 174.4020 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.3262 | n/a | n/a | pass | threads1_reused, not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3262 | 42.5485 | 130.43x | pass | not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.3262 | 8.1896 | n/a | not equivalent (Distances on staypoints) | not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.3262 | 85.6485 | n/a | fail (user sets differ) | threads1_reused, not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3262 | 2.3424 | 7.18x | pass | output row count differs, not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2916 | 46.1338 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2916 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2916 | 174.4020 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.2916 | n/a | n/a | pass | threads1_reused |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2916 | 42.5485 | 145.93x | pass |  |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.2916 | 8.1896 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.2916 | 85.6485 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2916 | 2.3424 | 8.03x | pass | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0653 | 48.7406 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0653 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0653 | 177.1743 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.0653 | n/a | n/a | pass |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0653 | 43.8318 | 670.91x | pass |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0653 | 8.4987 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0653 | 85.6485 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0653 | 2.4416 | 37.37x | pass | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0344 | 48.7406 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0344 | n/a | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0344 | 177.1743 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.0344 | n/a | n/a | pass |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0344 | 43.8318 | 1,275.46x | pass |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0344 | 8.4987 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0344 | 85.6485 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0344 | 2.4416 | 71.05x | pass | output row count differs |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0397 | 4.9708 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0397 | 45.9042 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0397 | 2.6986 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0397 | 20.7121 | 521.66x | pass | threads1_reused |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0397 | 4.6017 | 115.90x | pass |  |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0397 | 0.0576 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0397 | 8.6518 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0397 | 0.1271 | 3.20x | pass | output row count differs |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0531 | 4.9708 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0531 | 45.9042 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0531 | 2.6986 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0531 | 20.7121 | 390.39x | pass | threads1_reused |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0531 | 4.6017 | 86.74x | pass |  |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0531 | 0.0576 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0531 | 8.6518 | n/a | fail (user sets differ) | threads1_reused |
| measures | jump_lengths | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0531 | 0.1271 | 2.40x | pass | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0110 | 5.1366 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0110 | 47.0950 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0110 | 2.3780 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0110 | 20.7121 | 1,890.37x | pass |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0110 | 4.7756 | 435.86x | pass |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0110 | 0.0590 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0110 | 8.6518 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0110 | 0.1326 | 12.10x | pass | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0089 | 5.1366 | n/a | not equivalent (Planar distances in degrees) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0089 | 47.0950 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0089 | 2.3780 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0089 | 20.7121 | 2,338.24x | pass |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0089 | 4.7756 | 539.13x | pass |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0089 | 0.0590 | n/a | not equivalent (Distances on staypoints) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0089 | 8.6518 | n/a | fail (user sets differ) |  |
| measures | jump_lengths | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0089 | 0.1326 | 14.96x | pass | output row count differs |
| measures | k_radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0164 | 4.3666 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0159 | 4.3666 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0085 | 4.5458 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0117 | 4.5458 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1820 | 53.1079 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2224 | 53.1079 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0739 | 54.4915 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0532 | 54.4915 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5932 | 160.7257 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6209 | 160.7257 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2290 | 166.0683 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2192 | 166.0683 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0585 | 17.3461 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0568 | 17.3461 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0270 | 18.1937 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0226 | 18.1937 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0137 | 4.3798 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0111 | 4.3798 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 4.5430 | n/a | unverified |  |
| measures | k_radius_of_gyration | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 4.5430 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0989 | 52.3330 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0978 | 52.3330 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0292 | 53.9191 | n/a | unverified |  |
| measures | k_radius_of_gyration | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0223 | 53.9191 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2458 | 159.6732 | n/a | unverified | not_single_threaded |
| measures | k_radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2640 | 159.6732 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0803 | 164.6718 | n/a | unverified |  |
| measures | k_radius_of_gyration | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0616 | 164.6718 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0355 | 17.2408 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0358 | 17.2408 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0104 | 18.3036 | n/a | unverified |  |
| measures | k_radius_of_gyration | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0125 | 18.3036 | n/a | unverified |  |
| measures | location_frequency | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0131 | 2.8676 | 219.39x | pass |  |
| measures | location_frequency | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0131 | 1.6020 | 122.56x | pass |  |
| measures | location_frequency | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0126 | 2.8676 | 228.20x | pass |  |
| measures | location_frequency | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0126 | 1.6020 | 127.48x | pass |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0070 | 2.9896 | 426.40x | pass |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0070 | 1.6631 | 237.21x | pass |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0097 | 2.9896 | 308.82x | pass |  |
| measures | location_frequency | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0097 | 1.6631 | 171.80x | pass |  |
| measures | location_frequency | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1473 | 35.6542 | 242.05x | pass |  |
| measures | location_frequency | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1473 | 20.2838 | 137.70x | pass |  |
| measures | location_frequency | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1315 | 35.6542 | 271.17x | pass |  |
| measures | location_frequency | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1315 | 20.2838 | 154.27x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0662 | 37.1394 | 561.03x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0662 | 20.8900 | 315.56x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0632 | 37.1394 | 587.51x | pass |  |
| measures | location_frequency | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0632 | 20.8900 | 330.46x | pass |  |
| measures | location_frequency | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.4244 | 116.1593 | 273.71x | pass | not_single_threaded |
| measures | location_frequency | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4244 | 65.1313 | 153.47x | pass | output row count differs, not_single_threaded |
| measures | location_frequency | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.4213 | 116.1593 | 275.74x | pass |  |
| measures | location_frequency | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4213 | 65.1313 | 154.61x | pass | output row count differs |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2055 | 119.3309 | 580.70x | pass |  |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2055 | 66.9016 | 325.56x | pass | output row count differs |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1904 | 119.3309 | 626.69x | pass |  |
| measures | location_frequency | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1904 | 66.9016 | 351.34x | pass | output row count differs |
| measures | location_frequency | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0439 | 11.6498 | 265.18x | pass |  |
| measures | location_frequency | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0439 | 6.5515 | 149.13x | pass |  |
| measures | location_frequency | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0472 | 11.6498 | 246.85x | pass |  |
| measures | location_frequency | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0472 | 6.5515 | 138.82x | pass |  |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0168 | 12.0546 | 716.77x | pass |  |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0168 | 6.8723 | 408.63x | pass |  |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0236 | 12.0546 | 510.15x | pass |  |
| measures | location_frequency | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0236 | 6.8723 | 290.83x | pass |  |
| measures | location_frequency | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0099 | 2.8891 | 291.87x | pass |  |
| measures | location_frequency | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0099 | 1.6204 | 163.69x | pass |  |
| measures | location_frequency | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0102 | 2.8891 | 283.64x | pass |  |
| measures | location_frequency | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0102 | 1.6204 | 159.08x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0044 | 2.9795 | 670.37x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0044 | 1.6534 | 372.01x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0058 | 2.9795 | 515.01x | pass |  |
| measures | location_frequency | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0058 | 1.6534 | 285.79x | pass |  |
| measures | location_frequency | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0834 | 35.2132 | 422.39x | pass |  |
| measures | location_frequency | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0834 | 20.2047 | 242.36x | pass |  |
| measures | location_frequency | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0748 | 35.2132 | 470.81x | pass |  |
| measures | location_frequency | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0748 | 20.2047 | 270.14x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0228 | 36.5301 | 1,601.40x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0228 | 20.9578 | 918.74x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0227 | 36.5301 | 1,609.04x | pass |  |
| measures | location_frequency | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0227 | 20.9578 | 923.13x | pass |  |
| measures | location_frequency | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2071 | 113.7850 | 549.42x | pass | not_single_threaded |
| measures | location_frequency | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2071 | 64.1227 | 309.62x | pass | output row count differs, not_single_threaded |
| measures | location_frequency | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1392 | 113.7850 | 817.28x | pass |  |
| measures | location_frequency | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1392 | 64.1227 | 460.57x | pass | output row count differs |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0658 | 117.6962 | 1,789.16x | pass |  |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0658 | 66.4489 | 1,010.12x | pass | output row count differs |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0549 | 117.6962 | 2,144.72x | pass |  |
| measures | location_frequency | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0549 | 66.4489 | 1,210.87x | pass | output row count differs |
| measures | location_frequency | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0313 | 11.5688 | 369.20x | pass |  |
| measures | location_frequency | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0313 | 6.6112 | 210.99x | pass |  |
| measures | location_frequency | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0348 | 11.5688 | 332.62x | pass |  |
| measures | location_frequency | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0348 | 6.6112 | 190.08x | pass |  |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0090 | 12.2099 | 1,355.82x | pass |  |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0090 | 6.7382 | 748.22x | pass |  |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0103 | 12.2099 | 1,186.35x | pass |  |
| measures | location_frequency | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0103 | 6.7382 | 654.70x | pass |  |
| measures | max_distance_from_home | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0289 | 5.1092 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0268 | 5.1092 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0117 | 5.2611 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0163 | 5.2611 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3101 | 60.7976 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3947 | 60.7976 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0888 | 63.0595 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0625 | 63.0595 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.9281 | 186.1676 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.9561 | 186.1676 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3167 | 191.9306 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2482 | 191.9306 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0836 | 20.1141 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1001 | 20.1141 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0266 | 21.1036 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0271 | 21.1036 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0202 | 5.0373 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0182 | 5.0373 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 5.2986 | n/a | unverified |  |
| measures | max_distance_from_home | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0112 | 5.2986 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1647 | 60.7667 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1656 | 60.7667 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0460 | 63.5049 | n/a | unverified |  |
| measures | max_distance_from_home | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0242 | 63.5049 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3694 | 184.2790 | n/a | unverified | not_single_threaded |
| measures | max_distance_from_home | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3877 | 184.2790 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1216 | 192.3180 | n/a | unverified |  |
| measures | max_distance_from_home | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0494 | 192.3180 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0581 | 20.0584 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0618 | 20.0584 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0163 | 21.0554 | n/a | unverified |  |
| measures | max_distance_from_home | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0148 | 21.0554 | n/a | unverified |  |
| measures | maximum_distance | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0236 | 11.5612 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0236 | 2.0937 | 88.90x | pass | threads1_reused |
| measures | maximum_distance | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0236 | 1.1969 | 50.82x | pass |  |
| measures | maximum_distance | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0156 | 11.5612 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0156 | 2.0937 | 134.31x | pass | threads1_reused |
| measures | maximum_distance | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0156 | 1.1969 | 76.78x | pass |  |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0080 | 12.2964 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0080 | 2.0937 | 261.97x | pass |  |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0080 | 1.2373 | 154.82x | pass |  |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0078 | 12.2964 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0078 | 2.0937 | 269.72x | pass |  |
| measures | maximum_distance | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0078 | 1.2373 | 159.39x | pass |  |
| measures | maximum_distance | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2054 | 142.3663 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.2054 | 161.0795 | 784.13x | pass | threads1_reused |
| measures | maximum_distance | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2054 | 14.1336 | 68.80x | pass |  |
| measures | maximum_distance | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2281 | 142.3663 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2281 | 161.0795 | 706.27x | pass | threads1_reused |
| measures | maximum_distance | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2281 | 14.1336 | 61.97x | pass |  |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0622 | 150.5974 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0622 | 161.0795 | 2,589.76x | pass |  |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0622 | 14.6217 | 235.08x | pass |  |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0421 | 150.5974 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0421 | 161.0795 | 3,827.22x | pass |  |
| measures | maximum_distance | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0421 | 14.6217 | 347.41x | pass |  |
| measures | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6530 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.6530 | n/a | n/a | pass | threads1_reused |
| measures | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6530 | 43.6116 | 66.78x | pass |  |
| measures | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6944 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.6944 | n/a | n/a | pass | threads1_reused |
| measures | maximum_distance | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6944 | 43.6116 | 62.80x | pass |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1771 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.1771 | n/a | n/a | pass |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1771 | 44.5983 | 251.80x | pass |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1599 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.1599 | n/a | n/a | pass |  |
| measures | maximum_distance | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1599 | 44.5983 | 278.98x | pass |  |
| measures | maximum_distance | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0811 | 45.2764 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0811 | 20.5830 | 253.67x | pass | threads1_reused |
| measures | maximum_distance | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0811 | 4.6650 | 57.49x | pass |  |
| measures | maximum_distance | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0704 | 45.2764 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0704 | 20.5830 | 292.46x | pass | threads1_reused |
| measures | maximum_distance | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0704 | 4.6650 | 66.29x | pass |  |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0179 | 47.3936 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0179 | 20.5830 | 1,148.83x | pass |  |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0179 | 4.7767 | 266.61x | pass |  |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0163 | 47.3936 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0163 | 20.5830 | 1,263.72x | pass |  |
| measures | maximum_distance | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0163 | 4.7767 | 293.27x | pass |  |
| measures | maximum_distance | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0132 | 11.7354 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0132 | 2.0707 | 157.28x | pass | threads1_reused |
| measures | maximum_distance | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0132 | 1.1856 | 90.05x | pass |  |
| measures | maximum_distance | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0095 | 11.7354 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0095 | 2.0707 | 217.76x | pass | threads1_reused |
| measures | maximum_distance | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0095 | 1.1856 | 124.69x | pass |  |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0040 | 12.1873 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0040 | 2.0707 | 516.23x | pass |  |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0040 | 1.2347 | 307.82x | pass |  |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0028 | 12.1873 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0028 | 2.0707 | 740.92x | pass |  |
| measures | maximum_distance | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0028 | 1.2347 | 441.80x | pass |  |
| measures | maximum_distance | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1076 | 143.1285 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1076 | 155.8360 | 1,447.82x | pass | threads1_reused |
| measures | maximum_distance | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1076 | 13.9058 | 129.19x | pass |  |
| measures | maximum_distance | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0978 | 143.1285 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0978 | 155.8360 | 1,594.11x | pass | threads1_reused |
| measures | maximum_distance | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0978 | 13.9058 | 142.25x | pass |  |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0197 | 148.9069 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0197 | 155.8360 | 7,904.08x | pass |  |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0197 | 14.5207 | 736.50x | pass |  |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0139 | 148.9069 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0139 | 155.8360 | 11,250.56x | pass |  |
| measures | maximum_distance | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0139 | 14.5207 | 1,048.32x | pass |  |
| measures | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2694 | n/a | n/a | fail (user sets differ) | not_single_threaded |
| measures | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.2694 | n/a | n/a | pass | threads1_reused, not_single_threaded |
| measures | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2694 | 43.2759 | 160.61x | pass | not_single_threaded |
| measures | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2681 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.2681 | n/a | n/a | pass | threads1_reused |
| measures | maximum_distance | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2681 | 43.2759 | 161.43x | pass |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0580 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.0580 | n/a | n/a | pass |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0580 | 44.2551 | 763.14x | pass |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.0376 | n/a | n/a | fail (user sets differ) |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.0376 | n/a | n/a | pass |  |
| measures | maximum_distance | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0376 | 44.2551 | 1,176.56x | pass |  |
| measures | maximum_distance | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0394 | 45.2491 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0394 | 20.2509 | 513.99x | pass | threads1_reused |
| measures | maximum_distance | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0394 | 4.5804 | 116.25x | pass |  |
| measures | maximum_distance | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0292 | 45.2491 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0292 | 20.2509 | 694.42x | pass | threads1_reused |
| measures | maximum_distance | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0292 | 4.5804 | 157.07x | pass |  |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0086 | 47.8068 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0086 | 20.2509 | 2,356.85x | pass |  |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 4.7422 | 551.91x | pass |  |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0054 | 47.8068 | n/a | fail (user sets differ) | output row count differs |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0054 | 20.2509 | 3,720.47x | pass |  |
| measures | maximum_distance | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 4.7422 | 871.24x | pass |  |
| measures | mean_square_displacement | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0115 | 3.5723 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0115 | 0.7872 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0057 | 3.5723 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0057 | 0.7872 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0075 | 3.7186 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0075 | 0.8114 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0045 | 3.7186 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0045 | 0.8114 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0883 | 42.6356 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0883 | 9.4000 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0605 | 42.6356 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0605 | 9.4000 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0513 | 44.7944 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0513 | 9.7661 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0240 | 44.7944 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0240 | 9.7661 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2365 | 132.2062 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2365 | 29.6627 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2082 | 132.2062 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2082 | 29.6627 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1325 | 136.7697 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1325 | 29.9483 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0961 | 136.7697 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0961 | 29.9483 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0238 | 14.2127 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0238 | 3.1257 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0257 | 14.2127 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0257 | 3.1257 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0154 | 15.0628 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0154 | 3.2546 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0097 | 15.0628 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0097 | 3.2546 | n/a | fail (value differs at mean) |  |
| measures | mean_square_displacement | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0079 | 3.5399 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0079 | 0.7595 | 95.71x | pass |  |
| measures | mean_square_displacement | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0054 | 3.5399 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 0.7595 | 139.77x | pass |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0077 | 3.5871 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0077 | 0.8078 | 105.20x | pass |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0045 | 3.5871 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0045 | 0.8078 | 177.79x | pass |  |
| measures | mean_square_displacement | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0879 | 41.5693 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0879 | 9.1430 | 104.02x | pass |  |
| measures | mean_square_displacement | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1011 | 41.5693 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1011 | 9.1430 | 90.47x | pass |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0507 | 43.6191 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0507 | 9.6907 | 191.02x | pass |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0349 | 43.6191 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0349 | 9.6907 | 277.84x | pass |  |
| measures | mean_square_displacement | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2291 | 128.0590 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2291 | 28.0960 | 122.64x | pass |  |
| measures | mean_square_displacement | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1944 | 128.0590 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1944 | 28.0960 | 144.52x | pass |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1391 | 131.2636 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1391 | 28.9137 | 207.81x | pass |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0960 | 131.2636 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0960 | 28.9137 | 301.14x | pass |  |
| measures | mean_square_displacement | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0300 | 14.0943 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0300 | 3.0626 | 101.94x | pass |  |
| measures | mean_square_displacement | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0181 | 14.0943 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0181 | 3.0626 | 169.57x | pass |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0206 | 14.4581 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0206 | 3.1715 | 154.17x | pass |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0094 | 14.4581 | n/a | not equivalent (Per-user time evolution) |  |
| measures | mean_square_displacement | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0094 | 3.1715 | 337.51x | pass |  |
| measures | number_of_locations | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0153 | 0.4910 | 32.13x | pass |  |
| measures | number_of_locations | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0153 | 1.5718 | 102.87x | pass | not_single_threaded |
| measures | number_of_locations | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0153 | 1.2265 | 80.27x | pass |  |
| measures | number_of_locations | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0142 | 0.4910 | 34.67x | pass |  |
| measures | number_of_locations | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0142 | 1.5718 | 111.00x | pass | not_single_threaded |
| measures | number_of_locations | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0142 | 1.2265 | 86.61x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0061 | 0.5133 | 83.50x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0061 | 1.2683 | 206.32x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0061 | 1.2712 | 206.78x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0088 | 0.5133 | 58.02x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0088 | 1.2683 | 143.35x | pass |  |
| measures | number_of_locations | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0088 | 1.2712 | 143.67x | pass |  |
| measures | number_of_locations | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1638 | 6.1278 | 37.41x | pass |  |
| measures | number_of_locations | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1638 | 85.1728 | 519.91x | pass | not_single_threaded |
| measures | number_of_locations | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1638 | 14.6082 | 89.17x | pass |  |
| measures | number_of_locations | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1291 | 6.1278 | 47.48x | pass |  |
| measures | number_of_locations | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1291 | 85.1728 | 659.97x | pass | not_single_threaded |
| measures | number_of_locations | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1291 | 14.6082 | 113.19x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0598 | 6.3212 | 105.66x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0598 | 84.5674 | 1,413.59x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0598 | 15.2749 | 255.33x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0443 | 6.3212 | 142.55x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0443 | 84.5674 | 1,907.10x | pass |  |
| measures | number_of_locations | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0443 | 15.2749 | 344.47x | pass |  |
| measures | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3600 | 18.6809 | 51.90x | pass | not_single_threaded |
| measures | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 0.3600 | n/a | n/a | pass | not_single_threaded |
| measures | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3600 | 44.9324 | 124.83x | pass | not_single_threaded |
| measures | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3630 | 18.6809 | 51.46x | pass |  |
| measures | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 0.3630 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3630 | 44.9324 | 123.78x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1876 | 19.5326 | 104.11x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 0.1876 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1876 | 46.7751 | 249.32x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1777 | 19.5326 | 109.90x | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 0.1777 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1777 | 46.7751 | 263.18x | pass |  |
| measures | number_of_locations | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0465 | 1.9782 | 42.52x | pass |  |
| measures | number_of_locations | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0465 | 11.1427 | 239.52x | pass | not_single_threaded |
| measures | number_of_locations | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0465 | 4.8261 | 103.74x | pass |  |
| measures | number_of_locations | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0433 | 1.9782 | 45.65x | pass |  |
| measures | number_of_locations | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0433 | 11.1427 | 257.16x | pass | not_single_threaded |
| measures | number_of_locations | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0433 | 4.8261 | 111.38x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0162 | 2.0629 | 127.63x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0162 | 10.9564 | 677.88x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0162 | 5.1407 | 318.06x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0173 | 2.0629 | 119.48x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0173 | 10.9564 | 634.57x | pass |  |
| measures | number_of_locations | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0173 | 5.1407 | 297.74x | pass |  |
| measures | number_of_locations | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0087 | 0.4905 | 56.49x | pass |  |
| measures | number_of_locations | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0087 | 1.5469 | 178.16x | pass | not_single_threaded |
| measures | number_of_locations | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0087 | 1.2414 | 142.97x | pass |  |
| measures | number_of_locations | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0069 | 0.4905 | 71.22x | pass |  |
| measures | number_of_locations | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0069 | 1.5469 | 224.63x | pass | not_single_threaded |
| measures | number_of_locations | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0069 | 1.2414 | 180.26x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0034 | 0.5122 | 150.14x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0034 | 1.2558 | 368.14x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0034 | 1.2703 | 372.38x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0047 | 0.5122 | 109.81x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0047 | 1.2558 | 269.25x | pass |  |
| measures | number_of_locations | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0047 | 1.2703 | 272.35x | pass |  |
| measures | number_of_locations | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0578 | 5.8665 | 101.42x | pass |  |
| measures | number_of_locations | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0578 | 83.0977 | 1,436.65x | pass | not_single_threaded |
| measures | number_of_locations | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0578 | 14.6703 | 253.63x | pass |  |
| measures | number_of_locations | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0467 | 5.8665 | 125.53x | pass |  |
| measures | number_of_locations | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0467 | 83.0977 | 1,778.16x | pass | not_single_threaded |
| measures | number_of_locations | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0467 | 14.6703 | 313.92x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0156 | 6.1194 | 393.42x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0156 | 84.3922 | 5,425.65x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0156 | 15.4664 | 994.35x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0126 | 6.1194 | 485.85x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0126 | 84.3922 | 6,700.31x | pass |  |
| measures | number_of_locations | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0126 | 15.4664 | 1,227.95x | pass |  |
| measures | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0936 | 17.6243 | 188.35x | pass | not_single_threaded |
| measures | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 0.0936 | n/a | n/a | pass | not_single_threaded |
| measures | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0936 | 43.8890 | 469.03x | pass | not_single_threaded |
| measures | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0960 | 17.6243 | 183.55x | pass |  |
| measures | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 0.0960 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0960 | 43.8890 | 457.09x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0342 | 18.8571 | 551.02x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 0.0342 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0342 | 45.6455 | 1,333.80x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0270 | 18.8571 | 698.58x | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 0.0270 | n/a | n/a | pass |  |
| measures | number_of_locations | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0270 | 45.6455 | 1,690.98x | pass |  |
| measures | number_of_locations | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0248 | 1.9406 | 78.23x | pass |  |
| measures | number_of_locations | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0248 | 10.6943 | 431.09x | pass | not_single_threaded |
| measures | number_of_locations | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0248 | 4.8355 | 194.92x | pass |  |
| measures | number_of_locations | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0196 | 1.9406 | 98.88x | pass |  |
| measures | number_of_locations | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0196 | 10.6943 | 544.92x | pass | not_single_threaded |
| measures | number_of_locations | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0196 | 4.8355 | 246.39x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0062 | 2.0154 | 325.18x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0062 | 10.5490 | 1,702.10x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0062 | 5.0310 | 811.76x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0072 | 2.0154 | 280.48x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0072 | 10.5490 | 1,468.09x | pass |  |
| measures | number_of_locations | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0072 | 5.0310 | 700.16x | pass |  |
| measures | number_of_visits | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0060 | 0.1193 | n/a | unverified |  |
| measures | number_of_visits | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0058 | 0.1193 | n/a | unverified |  |
| measures | number_of_visits | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0069 | 0.1250 | n/a | unverified |  |
| measures | number_of_visits | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0101 | 0.1250 | n/a | unverified |  |
| measures | number_of_visits | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1034 | 1.4453 | n/a | unverified |  |
| measures | number_of_visits | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0606 | 1.4453 | n/a | unverified |  |
| measures | number_of_visits | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0631 | 1.4707 | n/a | unverified |  |
| measures | number_of_visits | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0632 | 1.4707 | n/a | unverified |  |
| measures | number_of_visits | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2143 | 4.4895 | n/a | unverified | not_single_threaded |
| measures | number_of_visits | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2001 | 4.4895 | n/a | unverified |  |
| measures | number_of_visits | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1903 | 4.6491 | n/a | unverified |  |
| measures | number_of_visits | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1879 | 4.6491 | n/a | unverified |  |
| measures | number_of_visits | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0164 | 0.4756 | n/a | unverified |  |
| measures | number_of_visits | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 0.4756 | n/a | unverified |  |
| measures | number_of_visits | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0172 | 0.4969 | n/a | unverified |  |
| measures | number_of_visits | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0241 | 0.4969 | n/a | unverified |  |
| measures | number_of_visits | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0033 | 0.1163 | n/a | unverified |  |
| measures | number_of_visits | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0024 | 0.1163 | n/a | unverified |  |
| measures | number_of_visits | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0032 | 0.1204 | n/a | unverified |  |
| measures | number_of_visits | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0049 | 0.1204 | n/a | unverified |  |
| measures | number_of_visits | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0199 | 1.3866 | n/a | unverified | not_single_threaded |
| measures | number_of_visits | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0176 | 1.3866 | n/a | unverified |  |
| measures | number_of_visits | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0134 | 1.4289 | n/a | unverified |  |
| measures | number_of_visits | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0121 | 1.4289 | n/a | unverified |  |
| measures | number_of_visits | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0551 | 4.1201 | n/a | unverified | not_single_threaded |
| measures | number_of_visits | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0347 | 4.1201 | n/a | unverified |  |
| measures | number_of_visits | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0376 | 4.4071 | n/a | unverified |  |
| measures | number_of_visits | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0254 | 4.4071 | n/a | unverified |  |
| measures | number_of_visits | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 0.4629 | n/a | unverified |  |
| measures | number_of_visits | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0062 | 0.4629 | n/a | unverified |  |
| measures | number_of_visits | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0063 | 0.4827 | n/a | unverified |  |
| measures | number_of_visits | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0066 | 0.4827 | n/a | unverified |  |
| measures | od_matrix | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0393 | 3.3942 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0393 | 0.6668 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0475 | 3.3942 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0475 | 0.6668 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0412 | 3.4899 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0412 | 0.7053 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0077 | 3.4899 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0077 | 0.7053 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.6375 | 40.5967 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.6375 | 8.2983 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.4246 | 40.5967 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.4246 | 8.2983 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.6771 | 42.4531 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.6771 | 8.6107 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0819 | 42.4531 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0819 | 8.6107 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.1931 | 129.9824 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.1931 | 24.3815 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 1.3359 | 129.9824 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.3359 | 24.3815 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.2865 | 135.4313 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.2865 | 26.0429 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2993 | 135.4313 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2993 | 26.0429 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1844 | 13.3242 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1844 | 2.6510 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1131 | 13.3242 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1131 | 2.6510 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1948 | 13.6994 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1948 | 2.7727 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0228 | 13.6994 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0228 | 2.7727 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0395 | 3.2828 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0395 | 0.6478 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0640 | 3.2828 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0640 | 0.6478 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0423 | 3.4196 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0423 | 0.6805 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0075 | 3.4196 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0075 | 0.6805 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.6403 | 40.2125 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.6403 | 8.1004 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3754 | 40.2125 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3754 | 8.1004 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.6769 | 41.7311 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.6769 | 8.5980 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0853 | 41.7311 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0853 | 8.5980 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.1798 | 126.9069 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.1798 | 23.1316 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 1.3535 | 126.9069 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.3535 | 23.1316 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.3075 | 131.5882 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.3075 | 24.2656 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2852 | 131.5882 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2852 | 24.2656 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1815 | 13.0825 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1815 | 2.5659 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1131 | 13.0825 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1131 | 2.5659 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1902 | 13.7314 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1902 | 2.7264 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0231 | 13.7314 | n/a | not equivalent (Flow totals per cell lack origin-destination pairs) | output row count differs |
| measures | od_matrix | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0231 | 2.7264 | n/a | not equivalent (OD aggregated to a 500 m grid) | output row count differs |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0109 | 2.8054 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0109 | 0.8521 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 0.9641 | 88.56x | pass |  |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0109 | 0.0788 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0109 | 1.6852 | n/a | fail (user sets differ) | threads1_reused |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0190 | 2.8054 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0190 | 0.8521 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0190 | 0.9641 | 50.79x | pass |  |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0190 | 0.0788 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0190 | 1.6852 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1461 | 33.4389 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1461 | 10.2839 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1461 | 11.5886 | 79.29x | pass |  |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.1461 | 0.7259 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1461 | 19.8002 | n/a | fail (user sets differ) | threads1_reused |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1581 | 33.4389 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1581 | 10.2839 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1581 | 11.5886 | 73.29x | pass |  |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1581 | 0.7259 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.1581 | 19.8002 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.4333 | 102.7651 | n/a | not equivalent (Planar distances in degrees) | not_single_threaded |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4333 | 31.3683 | n/a | not equivalent (Harness-written computation using planar degrees) | not_single_threaded |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4333 | 34.3896 | 79.36x | pass | not_single_threaded |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.4333 | 2.1616 | n/a | not equivalent (Gyration on staypoints) | output row count differs, not_single_threaded |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.4333 | 59.3399 | n/a | fail (user sets differ) | threads1_reused, not_single_threaded |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.4455 | 102.7651 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4455 | 31.3683 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4455 | 34.3896 | 77.20x | pass |  |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.4455 | 2.1616 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.4455 | 59.3399 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0449 | 11.2723 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0449 | 3.3881 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0449 | 3.7727 | 84.03x | pass |  |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0449 | 0.2298 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0449 | 6.3299 | n/a | fail (user sets differ) | threads1_reused |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0595 | 11.2723 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0595 | 3.3881 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0595 | 3.7727 | 63.38x | pass |  |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0595 | 0.2298 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0595 | 6.3299 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0108 | 2.7498 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0108 | 0.8438 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0108 | 0.9662 | 89.09x | pass |  |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0108 | 0.0780 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0108 | 1.6359 | n/a | fail (user sets differ) | threads1_reused |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0152 | 2.7498 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0152 | 0.8438 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0152 | 0.9662 | 63.74x | pass |  |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0152 | 0.0780 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0152 | 1.6359 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0844 | 32.6803 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0844 | 9.9380 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0844 | 11.6611 | 138.08x | pass |  |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0844 | 0.7217 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0844 | 19.5981 | n/a | fail (user sets differ) | threads1_reused |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0820 | 32.6803 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0820 | 9.9380 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0820 | 11.6611 | 142.24x | pass |  |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0820 | 0.7217 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0820 | 19.5981 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1683 | 98.8648 | n/a | not equivalent (Planar distances in degrees) | not_single_threaded |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1683 | 30.6325 | n/a | not equivalent (Harness-written computation using planar degrees) | not_single_threaded |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1683 | 34.0736 | 202.41x | pass | not_single_threaded |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.1683 | 2.1680 | n/a | not equivalent (Gyration on staypoints) | output row count differs, not_single_threaded |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.1683 | 60.6444 | n/a | fail (user sets differ) | threads1_reused, not_single_threaded |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2159 | 98.8648 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2159 | 30.6325 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2159 | 34.0736 | 157.85x | pass |  |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.2159 | 2.1680 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.2159 | 60.6444 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0297 | 11.0924 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0297 | 3.1991 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0297 | 3.7394 | 125.83x | pass |  |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0297 | 0.2268 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | tracktable-1.7.3+be837720 | ok / ok | 0.0297 | 6.4409 | n/a | fail (user sets differ) | threads1_reused |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0389 | 11.0924 | n/a | not equivalent (Planar distances in degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0389 | 3.1991 | n/a | not equivalent (Harness-written computation using planar degrees) |  |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0389 | 3.7394 | 96.03x | pass |  |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0389 | 0.2268 | n/a | not equivalent (Gyration on staypoints) | output row count differs |
| measures | radius_of_gyration | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | tracktable-1.7.3+be837720 | ok / ok | 0.0389 | 6.4409 | n/a | fail (user sets differ) | threads1_reused |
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
| measures | random_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0088 | 0.7722 | 87.92x | pass |  |
| measures | random_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0088 | 1.2511 | 142.45x | pass |  |
| measures | random_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0087 | 0.7722 | 89.26x | pass |  |
| measures | random_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0087 | 1.2511 | 144.62x | pass |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0069 | 0.8109 | 118.32x | pass |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0069 | 1.3001 | 189.69x | pass |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0078 | 0.8109 | 104.60x | pass |  |
| measures | random_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0078 | 1.3001 | 167.69x | pass |  |
| measures | random_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0766 | 9.3291 | 121.78x | pass | not_single_threaded |
| measures | random_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0766 | 14.9689 | 195.40x | pass | not_single_threaded |
| measures | random_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0888 | 9.3291 | 105.07x | pass |  |
| measures | random_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0888 | 14.9689 | 168.59x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0373 | 9.7774 | 262.13x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0373 | 15.5811 | 417.72x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0364 | 9.7774 | 268.95x | pass |  |
| measures | random_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0364 | 15.5811 | 428.60x | pass |  |
| measures | random_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3116 | 29.1931 | 93.67x | pass | not_single_threaded |
| measures | random_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3116 | 45.4507 | 145.84x | pass | not_single_threaded |
| measures | random_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3272 | 29.1931 | 89.22x | pass |  |
| measures | random_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3272 | 45.4507 | 138.91x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1098 | 30.1138 | 274.34x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1098 | 47.0505 | 428.63x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1015 | 30.1138 | 296.77x | pass |  |
| measures | random_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1015 | 47.0505 | 463.68x | pass |  |
| measures | random_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0240 | 3.1236 | 130.34x | pass |  |
| measures | random_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0240 | 4.9496 | 206.54x | pass |  |
| measures | random_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0264 | 3.1236 | 118.34x | pass |  |
| measures | random_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0264 | 4.9496 | 187.52x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0128 | 3.1853 | 249.17x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0128 | 5.0996 | 398.91x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0152 | 3.1853 | 209.94x | pass |  |
| measures | random_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0152 | 5.0996 | 336.10x | pass |  |
| measures | random_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0077 | 0.7537 | 97.58x | pass |  |
| measures | random_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0077 | 1.2516 | 162.05x | pass |  |
| measures | random_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0092 | 0.7537 | 82.24x | pass |  |
| measures | random_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0092 | 1.2516 | 136.58x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0071 | 0.7913 | 112.05x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0071 | 1.3195 | 186.83x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0078 | 0.7913 | 101.65x | pass |  |
| measures | random_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0078 | 1.3195 | 169.49x | pass |  |
| measures | random_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0617 | 9.0219 | 146.13x | pass | not_single_threaded |
| measures | random_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0617 | 14.9577 | 242.27x | pass | not_single_threaded |
| measures | random_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0592 | 9.0219 | 152.29x | pass |  |
| measures | random_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0592 | 14.9577 | 252.49x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0377 | 9.2355 | 245.16x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0377 | 15.5763 | 413.47x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0341 | 9.2355 | 270.61x | pass |  |
| measures | random_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0341 | 15.5763 | 456.39x | pass |  |
| measures | random_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1623 | 27.3830 | 168.71x | pass | not_single_threaded |
| measures | random_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1623 | 45.2292 | 278.66x | pass | not_single_threaded |
| measures | random_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1504 | 27.3830 | 182.05x | pass |  |
| measures | random_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1504 | 45.2292 | 300.69x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0970 | 28.2807 | 291.55x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0970 | 46.9373 | 483.88x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0880 | 28.2807 | 321.42x | pass |  |
| measures | random_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0880 | 46.9373 | 533.47x | pass |  |
| measures | random_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0201 | 3.0024 | 149.09x | pass |  |
| measures | random_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0201 | 4.9616 | 246.39x | pass |  |
| measures | random_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0221 | 3.0024 | 135.68x | pass |  |
| measures | random_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0221 | 4.9616 | 224.22x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0124 | 3.0671 | 247.59x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0124 | 5.0839 | 410.40x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0149 | 3.0671 | 205.60x | pass |  |
| measures | random_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0149 | 5.0839 | 340.79x | pass |  |
| measures | random_location_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0183 | 6.5102 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0239 | 6.5102 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0187 | 6.6770 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0074 | 6.6770 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1974 | 73.1995 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2156 | 73.1995 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2066 | 76.2608 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0363 | 76.2608 | n/a | unverified |  |
| measures | random_location_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6867 | 191.9038 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5516 | 191.9038 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7032 | 200.5112 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1113 | 200.5112 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0756 | 25.4802 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1040 | 25.4802 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0802 | 26.1910 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0135 | 26.1910 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0182 | 6.5828 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0244 | 6.5828 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0190 | 6.6942 | n/a | unverified |  |
| measures | random_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0071 | 6.6942 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1931 | 73.2099 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2250 | 73.2099 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2011 | 75.8905 | n/a | unverified |  |
| measures | random_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0347 | 75.8905 | n/a | unverified |  |
| measures | random_location_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6820 | 194.6875 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5614 | 194.6875 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7006 | 202.7207 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1063 | 202.7207 | n/a | unverified | output row count differs |
| measures | random_location_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0739 | 24.9799 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0964 | 24.9799 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0787 | 26.4188 | n/a | unverified |  |
| measures | random_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0132 | 26.4188 | n/a | unverified |  |
| measures | real_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0996 | 8.5555 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0996 | 154.6323 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0998 | 8.5555 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0998 | 154.6323 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0144 | 2.5796 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0144 | 163.9082 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0131 | 2.5796 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0131 | 163.9082 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.8957 | 96.6727 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.8957 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.8528 | 96.6727 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.8528 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0874 | 31.0658 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0874 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0900 | 31.0658 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0900 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.2772 | 295.7820 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.2772 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 2.3545 | 295.7820 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.3545 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2535 | 94.8281 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.2535 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3095 | 94.8281 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.3095 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3382 | 33.0323 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.3382 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3448 | 33.0323 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.3448 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0313 | 10.3667 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0313 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0299 | 10.3667 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0299 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1010 | 8.5775 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1010 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1027 | 8.5775 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1027 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0147 | 2.6480 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0147 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0133 | 2.6480 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.0133 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 1.1037 | 97.7103 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 1.1037 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.8522 | 97.7103 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.8522 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0971 | 31.1888 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0971 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0903 | 31.1888 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0903 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 2.3231 | 294.2623 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.3231 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 2.3501 | 294.2623 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.3501 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2792 | 95.0345 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.2792 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3111 | 95.0345 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.3111 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3427 | 32.9038 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.3427 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3420 | 32.9038 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.3420 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0333 | 10.5154 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0333 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0316 | 10.5154 | n/a | fail (value differs at ["420"]) |  |
| measures | real_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.0316 | n/a | n/a | fail (value differs at ["420"]) |  |
| measures | recency_rank | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0199 | 2.0928 | n/a | unverified |  |
| measures | recency_rank | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0227 | 2.0928 | n/a | unverified |  |
| measures | recency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0091 | 2.1479 | n/a | unverified |  |
| measures | recency_rank | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0136 | 2.1479 | n/a | unverified |  |
| measures | recency_rank | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2194 | 26.0820 | n/a | unverified |  |
| measures | recency_rank | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2101 | 26.0820 | n/a | unverified |  |
| measures | recency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0677 | 26.7703 | n/a | unverified |  |
| measures | recency_rank | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0652 | 26.7703 | n/a | unverified |  |
| measures | recency_rank | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5829 | 81.5712 | n/a | unverified | output row count differs |
| measures | recency_rank | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5762 | 81.5712 | n/a | unverified | output row count differs |
| measures | recency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1853 | 84.8418 | n/a | unverified | output row count differs |
| measures | recency_rank | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1752 | 84.8418 | n/a | unverified | output row count differs |
| measures | recency_rank | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0714 | 8.4169 | n/a | unverified |  |
| measures | recency_rank | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0843 | 8.4169 | n/a | unverified |  |
| measures | recency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0195 | 8.7464 | n/a | unverified |  |
| measures | recency_rank | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0276 | 8.7464 | n/a | unverified |  |
| measures | recency_rank | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0092 | 2.0847 | n/a | unverified |  |
| measures | recency_rank | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0094 | 2.0847 | n/a | unverified |  |
| measures | recency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0055 | 2.1284 | n/a | unverified |  |
| measures | recency_rank | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0087 | 2.1284 | n/a | unverified |  |
| measures | recency_rank | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0796 | 25.5898 | n/a | unverified | not_single_threaded |
| measures | recency_rank | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0850 | 25.5898 | n/a | unverified |  |
| measures | recency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0254 | 26.5730 | n/a | unverified |  |
| measures | recency_rank | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0267 | 26.5730 | n/a | unverified |  |
| measures | recency_rank | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1819 | 81.5425 | n/a | unverified | output row count differs, not_single_threaded |
| measures | recency_rank | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1590 | 81.5425 | n/a | unverified | output row count differs |
| measures | recency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0806 | 83.5578 | n/a | unverified | output row count differs |
| measures | recency_rank | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0617 | 83.5578 | n/a | unverified | output row count differs |
| measures | recency_rank | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0297 | 8.4211 | n/a | unverified |  |
| measures | recency_rank | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0327 | 8.4211 | n/a | unverified |  |
| measures | recency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 8.9488 | n/a | unverified |  |
| measures | recency_rank | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0137 | 8.9488 | n/a | unverified |  |
| measures | regularity | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0185 | 0.9092 | n/a | unverified |  |
| measures | regularity | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0153 | 0.9092 | n/a | unverified |  |
| measures | regularity | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0191 | 0.9921 | n/a | unverified |  |
| measures | regularity | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0063 | 0.9921 | n/a | unverified |  |
| measures | regularity | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1678 | 11.1073 | n/a | unverified |  |
| measures | regularity | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1598 | 11.1073 | n/a | unverified |  |
| measures | regularity | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1783 | 11.5200 | n/a | unverified |  |
| measures | regularity | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0417 | 11.5200 | n/a | unverified |  |
| measures | regularity | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.5400 | 35.0457 | n/a | unverified |  |
| measures | regularity | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.4502 | 35.0457 | n/a | unverified |  |
| measures | regularity | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.5582 | 36.8788 | n/a | unverified |  |
| measures | regularity | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1186 | 36.8788 | n/a | unverified |  |
| measures | regularity | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0538 | 3.8121 | n/a | unverified |  |
| measures | regularity | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0568 | 3.8121 | n/a | unverified |  |
| measures | regularity | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0575 | 3.8238 | n/a | unverified |  |
| measures | regularity | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0130 | 3.8238 | n/a | unverified |  |
| measures | regularity | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0194 | 0.8942 | n/a | unverified |  |
| measures | regularity | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0183 | 0.8942 | n/a | unverified |  |
| measures | regularity | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0196 | 0.9390 | n/a | unverified |  |
| measures | regularity | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0059 | 0.9390 | n/a | unverified |  |
| measures | regularity | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1761 | 10.6117 | n/a | unverified |  |
| measures | regularity | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1589 | 10.6117 | n/a | unverified |  |
| measures | regularity | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1857 | 11.0902 | n/a | unverified |  |
| measures | regularity | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0412 | 11.0902 | n/a | unverified |  |
| measures | regularity | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.5724 | 32.7365 | n/a | unverified |  |
| measures | regularity | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.4586 | 32.7365 | n/a | unverified |  |
| measures | regularity | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.5952 | 34.1697 | n/a | unverified |  |
| measures | regularity | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1149 | 34.1697 | n/a | unverified |  |
| measures | regularity | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0686 | 3.5756 | n/a | unverified |  |
| measures | regularity | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0594 | 3.5756 | n/a | unverified |  |
| measures | regularity | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0704 | 3.6904 | n/a | unverified |  |
| measures | regularity | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0128 | 3.6904 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1148 | 1.8218 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1012 | 1.8218 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0336 | 1.8744 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0146 | 1.8744 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.1433 | 21.6913 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.8542 | 21.6913 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.4733 | 22.5836 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1142 | 22.5836 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 3.8076 | 66.4481 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.3786 | 66.4481 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.8972 | 68.7807 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3582 | 68.7807 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3218 | 7.2874 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3353 | 7.2874 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1278 | 7.6459 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0356 | 7.6459 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1160 | 1.7944 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1014 | 1.7944 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0348 | 1.8643 | n/a | unverified |  |
| measures | trajectory_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0138 | 1.8643 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.1304 | 21.4584 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.8438 | 21.4584 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.4896 | 22.4599 | n/a | unverified |  |
| measures | trajectory_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1140 | 22.4599 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 3.8429 | 65.5775 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 2.3773 | 65.5775 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 1.9314 | 68.3719 | n/a | unverified |  |
| measures | trajectory_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3537 | 68.3719 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3332 | 7.2471 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2997 | 7.2471 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1435 | 7.4179 | n/a | unverified |  |
| measures | trajectory_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0361 | 7.4179 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1181 | 9.7671 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1032 | 9.7671 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0340 | 3.4138 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0144 | 3.4138 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 1.1706 | 107.3211 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.8251 | 107.3211 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.4713 | 41.3083 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1109 | 41.3083 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / timeout | 3.8724 | n/a | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / timeout | 2.4508 | n/a | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 1.9208 | 126.7169 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3624 | 126.7169 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3280 | 36.4991 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3199 | 36.4991 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1317 | 13.7379 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0363 | 13.7379 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1194 | 9.7143 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1037 | 9.7143 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0349 | 3.4500 | n/a | unverified |  |
| measures | trajectory_predictability | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0147 | 3.4500 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 1.2118 | 105.9756 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.8212 | 105.9756 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.4957 | 41.1454 | n/a | unverified |  |
| measures | trajectory_predictability | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1151 | 41.1454 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / timeout | 3.8801 | n/a | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / timeout | 2.4394 | n/a | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 1.9679 | 125.5195 | n/a | unverified |  |
| measures | trajectory_predictability | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3666 | 125.5195 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3849 | 36.3491 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3122 | 36.3491 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1465 | 13.6866 | n/a | unverified |  |
| measures | trajectory_predictability | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0359 | 13.6866 | n/a | unverified |  |
| measures | uncorrelated_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0119 | 2.9633 | 249.28x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0119 | 1.6822 | 141.51x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0106 | 2.9633 | 278.31x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0106 | 1.6822 | 157.99x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0043 | 3.0614 | 706.54x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0043 | 1.7170 | 396.27x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0064 | 3.0614 | 478.03x | pass |  |
| measures | uncorrelated_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0064 | 1.7170 | 268.10x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1313 | 36.5731 | 278.52x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1313 | 19.9546 | 151.97x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1006 | 36.5731 | 363.54x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1006 | 19.9546 | 198.35x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0348 | 38.1515 | 1,096.60x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0348 | 20.4594 | 588.07x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0355 | 38.1515 | 1,074.02x | pass |  |
| measures | uncorrelated_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0355 | 20.4594 | 575.96x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.3330 | 117.8424 | 353.88x | pass | not_single_threaded |
| measures | uncorrelated_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3330 | 61.8444 | 185.72x | pass | not_single_threaded |
| measures | uncorrelated_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.3421 | 117.8424 | 344.50x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3421 | 61.8444 | 180.80x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1125 | 122.9596 | 1,093.16x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1125 | 63.5928 | 565.37x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1009 | 122.9596 | 1,218.75x | pass |  |
| measures | uncorrelated_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1009 | 63.5928 | 630.32x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0376 | 11.9606 | 318.23x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0376 | 6.9849 | 185.85x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0392 | 11.9606 | 305.19x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0392 | 6.9849 | 178.23x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0107 | 12.5117 | 1,166.84x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 7.0105 | 653.80x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0134 | 12.5117 | 934.97x | pass |  |
| measures | uncorrelated_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0134 | 7.0105 | 523.88x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0103 | 2.9436 | 285.04x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0103 | 1.6435 | 159.14x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0066 | 2.9436 | 445.71x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0066 | 1.6435 | 248.85x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0047 | 3.0292 | 648.33x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0047 | 1.7263 | 369.46x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0067 | 3.0292 | 452.67x | pass |  |
| measures | uncorrelated_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0067 | 1.7263 | 257.96x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0883 | 36.1677 | 409.70x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0883 | 19.9962 | 226.51x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0626 | 36.1677 | 577.81x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0626 | 19.9962 | 319.46x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0334 | 37.8297 | 1,131.48x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0334 | 20.4543 | 611.79x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0332 | 37.8297 | 1,140.45x | pass |  |
| measures | uncorrelated_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0332 | 20.4543 | 616.64x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2327 | 115.9822 | 498.44x | pass | not_single_threaded |
| measures | uncorrelated_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2327 | 60.4356 | 259.73x | pass | not_single_threaded |
| measures | uncorrelated_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1734 | 115.9822 | 668.69x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1734 | 60.4356 | 348.44x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0944 | 121.4421 | 1,286.30x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0944 | 62.9186 | 666.43x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0860 | 121.4421 | 1,412.15x | pass |  |
| measures | uncorrelated_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0860 | 62.9186 | 731.63x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0276 | 11.8528 | 429.84x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0276 | 6.6407 | 240.83x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0297 | 11.8528 | 399.20x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0297 | 6.6407 | 223.66x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0100 | 12.2995 | 1,234.13x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0100 | 6.9580 | 698.16x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0139 | 12.2995 | 884.59x | pass |  |
| measures | uncorrelated_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0139 | 6.9580 | 500.42x | pass |  |
| measures | uncorrelated_location_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0440 | 12.7222 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0394 | 12.7222 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0289 | 13.0896 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 13.0896 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2926 | 145.6613 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2792 | 145.6613 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2951 | 153.4317 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0538 | 153.4317 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.9467 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.7786 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.9856 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1669 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1435 | 50.0454 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1544 | 50.0454 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0989 | 52.1221 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0203 | 52.1221 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0445 | 12.6245 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0371 | 12.6245 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0295 | 13.3657 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 13.3657 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2772 | 149.1880 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2794 | 149.1880 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2961 | 150.4297 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0535 | 150.4297 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.9481 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.7962 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.9875 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1671 | n/a | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1042 | 50.3661 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1595 | 50.3661 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0910 | 53.2321 | n/a | unverified |  |
| measures | uncorrelated_location_entropy | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 53.2321 | n/a | unverified |  |
| measures | visits_per_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0092 | 2.1769 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0092 | 0.0309 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0056 | 2.1769 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0056 | 0.0309 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0090 | 2.2227 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0090 | 0.0309 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0038 | 2.2227 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0038 | 0.0309 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0872 | 24.2205 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0872 | 0.3407 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0691 | 24.2205 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0691 | 0.3407 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0906 | 25.7542 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0906 | 0.3565 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0189 | 25.7542 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0189 | 0.3565 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2771 | 82.8881 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2771 | 1.0813 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2399 | 82.8881 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2399 | 1.0813 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2821 | 88.1944 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2821 | 1.1122 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0537 | 88.1944 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0537 | 1.1122 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0278 | 8.2056 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0278 | 0.1128 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0192 | 8.2056 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0192 | 0.1128 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0284 | 8.5116 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0284 | 0.1202 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0070 | 8.5116 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0070 | 0.1202 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0098 | 1.2751 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0098 | 0.0294 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0057 | 1.2751 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0057 | 0.0294 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0093 | 1.3273 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0093 | 0.0301 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0037 | 1.3273 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0037 | 0.0301 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0891 | 15.3075 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0891 | 0.3118 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0706 | 15.3075 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0706 | 0.3118 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0913 | 16.0393 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0913 | 0.3330 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0192 | 16.0393 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0192 | 0.3330 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2807 | 47.6326 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2807 | 0.9726 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2361 | 47.6326 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2361 | 0.9726 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2824 | 49.3529 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2824 | 1.0054 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0498 | 49.3529 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0498 | 1.0054 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0279 | 5.0537 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0279 | 0.1074 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0194 | 5.0537 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0194 | 0.1074 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0288 | 5.2982 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0288 | 0.1173 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0067 | 5.2982 | n/a | not equivalent (Wired to a travelled-distance distribution) | output row count differs |
| measures | visits_per_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0067 | 0.1173 | n/a | fail (candidate error: ValueError: coordinate-to-location-ID mapping is not unique) | output row count differs |
| measures | visits_per_time_unit | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0143 | 0.0329 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0055 | 0.0329 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0091 | 0.0344 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0040 | 0.0344 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0507 | 0.4599 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0279 | 0.4599 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0535 | 0.4942 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0145 | 0.4942 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1242 | 1.7108 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0742 | 1.7108 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1271 | 1.8061 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0348 | 1.8061 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 0.1401 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0118 | 0.1401 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0226 | 0.1462 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0067 | 0.1462 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0086 | 0.0195 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0057 | 0.0195 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0090 | 0.0199 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0041 | 0.0199 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0884 | 0.2849 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0277 | 0.2849 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0532 | 0.2983 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0141 | 0.2983 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1225 | 1.0418 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0729 | 1.0418 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1247 | 1.0800 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0361 | 1.0800 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0254 | 0.0881 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0118 | 0.0881 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0266 | 0.0919 | n/a | unverified | output row count differs |
| measures | visits_per_time_unit | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0064 | 0.0919 | n/a | unverified | output row count differs |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0107 | 1.1992 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0107 | 0.3945 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0107 | 2.7018 | 252.50x | pass | threads1_reused |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0107 | 0.6355 | 59.39x | pass |  |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0170 | 1.1992 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0170 | 0.3945 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0170 | 2.7018 | 158.93x | pass | threads1_reused |
| measures | waiting_times | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0170 | 0.6355 | 37.38x | pass |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0092 | 1.2164 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0092 | 0.4021 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0092 | 2.7018 | 292.88x | pass |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0092 | 0.6540 | 70.89x | pass |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0118 | 1.2164 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0118 | 0.4021 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0118 | 2.7018 | 228.02x | pass |  |
| measures | waiting_times | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0118 | 0.6540 | 55.19x | pass |  |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1510 | 14.7961 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1510 | 4.6386 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1510 | 179.5346 | 1,189.03x | pass | threads1_reused |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1510 | 7.5395 | 49.93x | pass |  |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1692 | 14.7961 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1692 | 4.6386 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1692 | 179.5346 | 1,061.16x | pass | threads1_reused |
| measures | waiting_times | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1692 | 7.5395 | 44.56x | pass |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0557 | 15.5525 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0557 | 4.8609 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0557 | 179.5346 | 3,224.03x | pass |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0557 | 7.6643 | 137.63x | pass |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0530 | 15.5525 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0530 | 4.8609 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0530 | 179.5346 | 3,388.42x | pass |  |
| measures | waiting_times | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0530 | 7.6643 | 144.65x | pass |  |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.4169 | 49.6777 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4169 | 14.3539 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.4169 | n/a | n/a | pass | threads1_reused |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4169 | 22.9788 | 55.12x | pass |  |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.4449 | 49.6777 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4449 | 14.3539 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.4449 | n/a | n/a | pass | threads1_reused |
| measures | waiting_times | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4449 | 22.9788 | 51.65x | pass |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.2172 | 50.9823 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2172 | 14.8562 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.2172 | n/a | n/a | pass |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2172 | 23.7117 | 109.15x | pass |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.2038 | 50.9823 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2038 | 14.8562 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.2038 | n/a | n/a | pass |  |
| measures | waiting_times | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2038 | 23.7117 | 116.33x | pass |  |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0490 | 4.6828 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0490 | 1.5309 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0490 | 22.8843 | 467.43x | pass | threads1_reused |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0490 | 2.4930 | 50.92x | pass |  |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0658 | 4.6828 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0658 | 1.5309 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0658 | 22.8843 | 347.53x | pass | threads1_reused |
| measures | waiting_times | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0658 | 2.4930 | 37.86x | pass |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0200 | 4.8609 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0200 | 1.5891 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0200 | 22.8843 | 1,145.95x | pass |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0200 | 2.6002 | 130.21x | pass |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0272 | 4.8609 | n/a | fail (value differs at ["49662"]) | output row count differs |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0272 | 1.5891 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0272 | 22.8843 | 841.28x | pass |  |
| measures | waiting_times | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0272 | 2.6002 | 95.59x | pass |  |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0053 | 0.6711 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0053 | 0.3923 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0053 | 2.5853 | 490.58x | pass | threads1_reused |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0053 | 0.6094 | 115.63x | pass |  |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0054 | 0.6711 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0054 | 0.3923 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0054 | 2.5853 | 479.11x | pass | threads1_reused |
| measures | waiting_times | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0054 | 0.6094 | 112.93x | pass |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0047 | 0.6949 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0047 | 0.4044 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0047 | 2.5853 | 550.59x | pass |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0047 | 0.6314 | 134.48x | pass |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0066 | 0.6949 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0066 | 0.4044 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0066 | 2.5853 | 389.02x | pass |  |
| measures | waiting_times | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0066 | 0.6314 | 95.01x | pass |  |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0318 | 8.1559 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0318 | 4.5508 | n/a | fail (user sets differ) | not_single_threaded |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0318 | 169.8893 | 5,342.82x | pass | threads1_reused, not_single_threaded |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0318 | 7.3364 | 230.72x | pass | not_single_threaded |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0446 | 8.1559 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0446 | 4.5508 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0446 | 169.8893 | 3,807.71x | pass | threads1_reused |
| measures | waiting_times | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0446 | 7.3364 | 164.43x | pass |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0211 | 8.3124 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0211 | 4.7523 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0211 | 169.8893 | 8,062.60x | pass |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0211 | 7.5589 | 358.73x | pass |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0214 | 8.3124 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0214 | 4.7523 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0214 | 169.8893 | 7,954.82x | pass |  |
| measures | waiting_times | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0214 | 7.5589 | 353.93x | pass |  |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.1159 | 25.2009 | n/a | fail (value differs at ["420"]) | output row count differs, not_single_threaded |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1159 | 13.9444 | n/a | fail (user sets differ) | not_single_threaded |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.1159 | n/a | n/a | pass | threads1_reused, not_single_threaded |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1159 | 21.8721 | 188.79x | pass | not_single_threaded |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.1091 | 25.2009 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1091 | 13.9444 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.1091 | n/a | n/a | pass | threads1_reused |
| measures | waiting_times | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1091 | 21.8721 | 200.55x | pass |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0698 | 25.7903 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0698 | 14.6070 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.0698 | n/a | n/a | pass |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0698 | 22.9592 | 329.15x | pass |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0514 | 25.7903 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0514 | 14.6070 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.0514 | n/a | n/a | pass |  |
| measures | waiting_times | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0514 | 22.9592 | 446.85x | pass |  |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0109 | 2.6472 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0109 | 1.5394 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0109 | 23.4946 | 2,155.09x | pass | threads1_reused |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0109 | 2.4108 | 221.14x | pass |  |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0150 | 2.6472 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0150 | 1.5394 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0150 | 23.4946 | 1,565.68x | pass | threads1_reused |
| measures | waiting_times | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0150 | 2.4108 | 160.66x | pass |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | humobi-0.1.17+fd7f3796 | ok / ok | 0.0089 | 2.7373 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0089 | 1.5517 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0089 | 23.4946 | 2,638.27x | pass |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0089 | 2.5019 | 280.95x | pass |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | humobi-0.1.17+fd7f3796 | ok / ok | 0.0105 | 2.7373 | n/a | fail (value differs at ["420"]) | output row count differs |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0105 | 1.5517 | n/a | fail (user sets differ) |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0105 | 23.4946 | 2,235.45x | pass |  |
| measures | waiting_times | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0105 | 2.5019 | 238.05x | pass |  |
| measures | work_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0185 | 0.0173 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0185 | 0.1742 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0236 | 0.0173 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0236 | 0.1742 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0180 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0180 | 0.1813 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0213 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0213 | 0.1813 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.1181 | 0.0230 | n/a | not equivalent (OSNA method on staypoints) | not_single_threaded |
| measures | work_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1181 | 1.7215 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs, not_single_threaded |
| measures | work_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1472 | 0.0230 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1472 | 1.7215 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0962 | 0.0236 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0962 | 1.8035 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0474 | 0.0236 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0474 | 1.8035 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.3441 | 0.0284 | n/a | not equivalent (OSNA method on staypoints) | not_single_threaded |
| measures | work_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3441 | 5.3310 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs, not_single_threaded |
| measures | work_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.2838 | 0.0284 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2838 | 5.3310 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.3011 | 0.0298 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3011 | 5.5657 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1014 | 0.0298 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1014 | 5.5657 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0435 | 0.0178 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0435 | 0.5705 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0474 | 0.0178 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | indexed | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0474 | 0.5705 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0375 | 0.0185 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0375 | 0.6065 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0277 | 0.0185 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | indexed | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0277 | 0.6065 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0170 | 0.0172 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0170 | 0.1582 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0141 | 0.0172 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0141 | 0.1582 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0169 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0169 | 0.1664 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0200 | 0.0182 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b1412 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0200 | 0.1664 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.1036 | 0.0228 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1036 | 1.5332 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.1225 | 0.0228 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.1225 | 1.5332 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0891 | 0.0240 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0891 | 1.6172 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0365 | 0.0240 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b16947 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0365 | 1.6172 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.3178 | 0.0285 | n/a | not equivalent (OSNA method on staypoints) | not_single_threaded |
| measures | work_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.3178 | 4.7014 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs, not_single_threaded |
| measures | work_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.2420 | 0.0285 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2420 | 4.7014 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.2774 | 0.0304 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.2774 | 4.9389 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0701 | 0.0304 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b51406 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0701 | 4.9389 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0381 | 0.0180 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0381 | 0.5127 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0383 | 0.0180 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | presorted | 1 | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0383 | 0.5127 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | trackintel-1.4.2+ccb2621b | ok / ok | 0.0350 | 0.0180 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da pandas | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0350 | 0.5702 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | trackintel-1.4.2+ccb2621b | ok / ok | 0.0244 | 0.0180 | n/a | not equivalent (OSNA method on staypoints) |  |
| measures | work_location | b5649 | presorted | default | fastmob-0.3.4+7462b9da polars | transbigdata-0.5.3+b6de8cb6 | ok / ok | 0.0244 | 0.5702 | n/a | not equivalent (Distinct trip and stay workflow) | output row count differs |
| preprocessing | cluster | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 28.7165 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 23.3298 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 15.5404 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.2324 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 2.5678 | 295.0549 | n/a | unverified |  |
| preprocessing | cluster | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 2.1971 | 295.0549 | n/a | unverified |  |
| preprocessing | cluster | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 1.3488 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.2507 | n/a | n/a | unverified |  |
| preprocessing | cluster | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2505 | 14.5955 | n/a | unverified |  |
| preprocessing | cluster | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3049 | 14.5955 | n/a | unverified |  |
| preprocessing | cluster | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1082 | 14.6743 | n/a | unverified |  |
| preprocessing | cluster | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0355 | 14.6743 | n/a | unverified |  |
| preprocessing | cluster | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 9.4933 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 7.9660 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 5.1689 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.7652 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 19.1614 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 14.9303 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 6.2142 | n/a | n/a | unverified |  |
| preprocessing | cluster | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 1.5903 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.8462 | 294.0982 | n/a | unverified |  |
| preprocessing | cluster | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.7289 | 294.0982 | n/a | unverified |  |
| preprocessing | cluster | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.5589 | n/a | n/a | unverified |  |
| preprocessing | cluster | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 0.1753 | n/a | n/a | unverified |  |
| preprocessing | cluster | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2098 | 14.0259 | n/a | unverified |  |
| preprocessing | cluster | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2649 | 14.0259 | n/a | unverified |  |
| preprocessing | cluster | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0455 | 15.2308 | n/a | unverified |  |
| preprocessing | cluster | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0276 | 15.2308 | n/a | unverified |  |
| preprocessing | cluster | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / timeout | 6.5194 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / timeout | 5.2809 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / skipped | 2.2285 | n/a | n/a | unverified |  |
| preprocessing | cluster | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / skipped | 0.5455 | n/a | n/a | unverified |  |
| preprocessing | compress | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 5.2191 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 5.2191 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 5.2191 | 163.5606 | 31.34x | pass | output row count differs |
| preprocessing | compress | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 6.3265 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 6.3265 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 6.3265 | 163.5606 | 25.85x | pass | output row count differs |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3523 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 1.3523 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.3523 | 168.3692 | 124.50x | pass | output row count differs |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.5183 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 1.5183 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.5183 | 168.3692 | 110.89x | pass | output row count differs |
| preprocessing | compress | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.6557 | 251.8847 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.6557 | 100.6404 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6557 | 15.3221 | 23.37x | pass |  |
| preprocessing | compress | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.8058 | 251.8847 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.8058 | 100.6404 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.8058 | 15.3221 | 19.02x | pass |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1811 | 288.0577 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1811 | 100.6404 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1811 | 15.8243 | 87.37x | pass |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2180 | 288.0577 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2180 | 100.6404 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2180 | 15.8243 | 72.59x | pass |  |
| preprocessing | compress | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0643 | 26.1246 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0643 | 4.1530 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0643 | 1.5506 | 24.13x | pass |  |
| preprocessing | compress | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0873 | 26.1246 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0873 | 4.1530 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0873 | 1.5506 | 17.76x | pass |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0238 | 26.8590 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0238 | 4.1530 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0238 | 1.5814 | 66.43x | pass |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0301 | 26.8590 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0301 | 4.1530 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0301 | 1.5814 | 52.62x | pass |  |
| preprocessing | compress | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.7365 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 1.7365 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.7365 | 56.2007 | 32.36x | pass |  |
| preprocessing | compress | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 2.1274 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 2.1274 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 2.1274 | 56.2007 | 26.42x | pass |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5052 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.5052 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5052 | 57.7574 | 114.33x | pass |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5647 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.5647 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5647 | 57.7574 | 102.27x | pass |  |
| preprocessing | compress | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6589 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 1.6589 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.6589 | 154.0923 | 92.89x | pass | output row count differs |
| preprocessing | compress | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9969 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 1.9969 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.9969 | 154.0923 | 77.17x | pass | output row count differs |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6751 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 0.6751 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6751 | 155.5798 | 230.47x | pass | output row count differs |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6155 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 0.6155 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.6155 | 155.5798 | 252.78x | pass | output row count differs |
| preprocessing | compress | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2385 | 250.9275 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.2385 | 90.3658 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2385 | 14.7008 | 61.64x | pass |  |
| preprocessing | compress | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3093 | 250.9275 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.3093 | 90.3658 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3093 | 14.7008 | 47.53x | pass |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0908 | 263.3489 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0908 | 90.3658 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0908 | 14.9349 | 164.45x | pass |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1097 | 263.3489 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1097 | 90.3658 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1097 | 14.9349 | 136.18x | pass |  |
| preprocessing | compress | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0335 | 26.3814 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0335 | 4.1726 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0335 | 1.5040 | 44.85x | pass |  |
| preprocessing | compress | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0483 | 26.3814 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0483 | 4.1726 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0483 | 1.5040 | 31.15x | pass |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0170 | 26.8158 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0170 | 4.1726 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0170 | 1.5112 | 88.70x | pass |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0226 | 26.8158 | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0226 | 4.1726 | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0226 | 1.5112 | 66.85x | pass |  |
| preprocessing | compress | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5899 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.5899 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5899 | 53.4736 | 90.65x | pass |  |
| preprocessing | compress | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.7313 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.7313 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) | threads1_reused |
| preprocessing | compress | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7313 | 53.4736 | 73.12x | pass |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2712 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.2712 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2712 | 54.2012 | 199.84x | pass |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2465 | n/a | n/a | not equivalent (Drops points instead of merging them) |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.2465 | n/a | n/a | not equivalent (Collapses detected stop segments only and keeps moving points) |  |
| preprocessing | compress | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2465 | 54.2012 | 219.88x | pass |  |
| preprocessing | filter | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 6.1680 | 76.2386 | 12.36x | pass | threads1_reused |
| preprocessing | filter | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 6.1680 | 244.1066 | 39.58x | pass | output row count differs |
| preprocessing | filter | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 6.7193 | 76.2386 | 11.35x | pass | threads1_reused |
| preprocessing | filter | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 6.7193 | 244.1066 | 36.33x | pass | output row count differs |
| preprocessing | filter | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 1.9243 | 76.2386 | 39.62x | pass |  |
| preprocessing | filter | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.9243 | 243.7622 | 126.68x | pass | output row count differs |
| preprocessing | filter | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 1.3590 | 76.2386 | 56.10x | pass |  |
| preprocessing | filter | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.3590 | 243.7622 | 179.36x | pass | output row count differs |
| preprocessing | filter | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.7442 | 1.6080 | 2.16x | pass | threads1_reused |
| preprocessing | filter | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7442 | 21.7971 | 29.29x | pass | output row count differs |
| preprocessing | filter | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.8613 | 1.6080 | 1.87x | pass | threads1_reused |
| preprocessing | filter | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.8613 | 21.7971 | 25.31x | pass | output row count differs |
| preprocessing | filter | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.2752 | 1.6080 | 5.84x | pass |  |
| preprocessing | filter | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2752 | 22.8637 | 83.08x | pass | output row count differs |
| preprocessing | filter | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2486 | 1.6080 | 6.47x | pass |  |
| preprocessing | filter | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2486 | 22.8637 | 91.98x | pass | output row count differs |
| preprocessing | filter | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0673 | 0.1176 | 1.75x | pass | threads1_reused |
| preprocessing | filter | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0673 | 2.0884 | 31.04x | pass |  |
| preprocessing | filter | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0986 | 0.1176 | 1.19x | pass | threads1_reused |
| preprocessing | filter | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0986 | 2.0884 | 21.17x | pass |  |
| preprocessing | filter | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0282 | 0.1176 | 4.18x | pass |  |
| preprocessing | filter | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0282 | 2.1278 | 75.54x | pass |  |
| preprocessing | filter | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0268 | 0.1176 | 4.39x | pass |  |
| preprocessing | filter | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0268 | 2.1278 | 79.32x | pass |  |
| preprocessing | filter | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 2.0075 | 12.6004 | 6.28x | pass | threads1_reused |
| preprocessing | filter | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 2.0075 | 81.7650 | 40.73x | pass | output row count differs |
| preprocessing | filter | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 2.1149 | 12.6004 | 5.96x | pass | threads1_reused |
| preprocessing | filter | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 2.1149 | 81.7650 | 38.66x | pass | output row count differs |
| preprocessing | filter | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.7013 | 12.6004 | 17.97x | pass |  |
| preprocessing | filter | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7013 | 83.2396 | 118.69x | pass | output row count differs |
| preprocessing | filter | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.5034 | 12.6004 | 25.03x | pass |  |
| preprocessing | filter | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5034 | 83.2396 | 165.34x | pass | output row count differs |
| preprocessing | filter | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 2.5031 | 77.7899 | 31.08x | pass | threads1_reused |
| preprocessing | filter | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 2.5031 | 222.7576 | 88.99x | pass | output row count differs |
| preprocessing | filter | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 2.2160 | 77.7899 | 35.10x | pass | threads1_reused |
| preprocessing | filter | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 2.2160 | 222.7576 | 100.52x | pass | output row count differs |
| preprocessing | filter | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 1.5819 | 77.7899 | 49.17x | pass |  |
| preprocessing | filter | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.5819 | 223.4455 | 141.25x | pass | output row count differs |
| preprocessing | filter | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.8435 | 77.7899 | 92.22x | pass |  |
| preprocessing | filter | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.8435 | 223.4455 | 264.91x | pass | output row count differs |
| preprocessing | filter | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.3041 | 1.6114 | 5.30x | pass | threads1_reused |
| preprocessing | filter | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3041 | 20.3740 | 67.01x | pass | output row count differs |
| preprocessing | filter | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2558 | 1.6114 | 6.30x | pass | threads1_reused |
| preprocessing | filter | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2558 | 20.3740 | 79.65x | pass | output row count differs |
| preprocessing | filter | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1787 | 1.6114 | 9.02x | pass |  |
| preprocessing | filter | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1787 | 21.1727 | 118.46x | pass | output row count differs |
| preprocessing | filter | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1147 | 1.6114 | 14.04x | pass |  |
| preprocessing | filter | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1147 | 21.1727 | 184.54x | pass | output row count differs |
| preprocessing | filter | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0517 | 0.1198 | 2.32x | pass | threads1_reused |
| preprocessing | filter | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0517 | 1.9961 | 38.65x | pass |  |
| preprocessing | filter | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0438 | 0.1198 | 2.74x | pass | threads1_reused |
| preprocessing | filter | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0438 | 1.9961 | 45.59x | pass |  |
| preprocessing | filter | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0242 | 0.1198 | 4.95x | pass |  |
| preprocessing | filter | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0242 | 2.0282 | 83.82x | pass |  |
| preprocessing | filter | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0216 | 0.1198 | 5.56x | pass |  |
| preprocessing | filter | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0216 | 2.0282 | 94.07x | pass |  |
| preprocessing | filter | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.8073 | 12.5801 | 15.58x | pass | threads1_reused |
| preprocessing | filter | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.8073 | 75.8338 | 93.93x | pass | output row count differs |
| preprocessing | filter | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.7186 | 12.5801 | 17.51x | pass | threads1_reused |
| preprocessing | filter | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7186 | 75.8338 | 105.52x | pass | output row count differs |
| preprocessing | filter | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.5366 | 12.5801 | 23.45x | pass |  |
| preprocessing | filter | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5366 | 76.2200 | 142.05x | pass | output row count differs |
| preprocessing | filter | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2727 | 12.5801 | 46.13x | pass |  |
| preprocessing | filter | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.2727 | 76.2200 | 279.51x | pass | output row count differs |
| preprocessing | interpolate_linear | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 3.6783 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 3.7561 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 1.8426 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 1.7035 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.5296 | 24.3342 | 45.95x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.5685 | 24.3342 | 42.80x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2171 | 23.7216 | 109.25x | pass |  |
| preprocessing | interpolate_linear | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1917 | 23.7216 | 123.75x | pass |  |
| preprocessing | interpolate_linear | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0964 | 2.8707 | 29.77x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0835 | 2.8707 | 34.40x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0317 | 2.3317 | 73.48x | pass |  |
| preprocessing | interpolate_linear | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0313 | 2.3317 | 74.58x | pass |  |
| preprocessing | interpolate_linear | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 1.3004 | 89.3703 | 68.72x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 1.3514 | 89.3703 | 66.13x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.6800 | 88.1447 | 129.62x | pass |  |
| preprocessing | interpolate_linear | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.6120 | 88.1447 | 144.03x | pass |  |
| preprocessing | interpolate_linear | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 1.5134 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 1.6880 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / timeout | 1.1507 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / timeout | 1.0100 | n/a | n/a | pass |  |
| preprocessing | interpolate_linear | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2256 | 24.8040 | 109.93x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2444 | 24.8040 | 101.48x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.1536 | 23.8356 | 155.13x | pass |  |
| preprocessing | interpolate_linear | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1382 | 23.8356 | 172.51x | pass |  |
| preprocessing | interpolate_linear | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0306 | 3.0193 | 98.73x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0381 | 3.0193 | 79.33x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0212 | 2.3338 | 110.00x | pass |  |
| preprocessing | interpolate_linear | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0201 | 2.3338 | 116.02x | pass |  |
| preprocessing | interpolate_linear | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.5718 | 89.9400 | 157.31x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.5480 | 89.9400 | 164.11x | pass | not_single_threaded |
| preprocessing | interpolate_linear | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.4330 | 88.7883 | 205.04x | pass |  |
| preprocessing | interpolate_linear | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.3652 | 88.7883 | 243.12x | pass |  |
| preprocessing | outlier_hampel | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 5.4837 | 143.1631 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 5.4274 | 143.1631 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 1.9363 | 141.7321 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 1.4080 | 141.7321 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.7836 | 39.4585 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.9127 | 39.4585 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.8255 | 41.1053 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2604 | 41.1053 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0894 | 6.9080 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.1062 | 6.9080 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0409 | 6.0809 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0430 | 6.0809 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 1.9603 | 63.2740 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 1.9388 | 63.2740 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.7258 | 60.5114 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.5361 | 60.5114 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 3.5336 | 145.7780 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 3.1122 | 145.7780 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 1.6902 | 139.6751 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 1.1354 | 139.6751 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.4644 | 38.6317 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.5021 | 38.6317 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.2763 | 41.0642 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.2101 | 41.0642 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0574 | 6.7076 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0760 | 6.7076 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.0367 | 6.2108 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.0392 | 6.2108 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 1.3069 | 61.9418 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 1.1896 | 61.9418 | n/a | unverified | output row count differs, not_single_threaded |
| preprocessing | outlier_hampel | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | ptrail-1.0+0c631600 | ok / ok | 0.6389 | 60.3185 | n/a | unverified | output row count differs |
| preprocessing | outlier_hampel | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | ptrail-1.0+0c631600 | ok / ok | 0.4540 | 60.3185 | n/a | unverified | output row count differs |
| preprocessing | segment_angle_change | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 5.3160 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 5.1225 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1948 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0648 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5523 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6336 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2514 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2581 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1034 | 252.4680 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1145 | 252.4680 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0361 | 257.1006 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0592 | 257.1006 | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.8431 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.8526 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4633 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4474 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.6982 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.2659 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0638 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9437 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4265 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4575 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2155 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2220 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0523 | 252.4190 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0683 | 252.4190 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0344 | 255.6917 | n/a | unverified |  |
| preprocessing | segment_angle_change | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0529 | 255.6917 | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2251 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2201 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4403 | n/a | n/a | unverified |  |
| preprocessing | segment_angle_change | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3981 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.0604 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 3.0604 | 97.4680 | 31.85x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.8438 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 2.8438 | 97.4680 | 34.27x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9545 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.9545 | 97.4680 | 102.12x | pass |  |
| preprocessing | segment_observation_gap | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8274 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.8274 | 97.4680 | 117.79x | pass |  |
| preprocessing | segment_observation_gap | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3959 | 145.8549 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.3959 | 1.9349 | 4.89x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4781 | 145.8549 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.4781 | 1.9349 | 4.05x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1330 | 157.2267 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1330 | 1.9349 | 14.55x | pass |  |
| preprocessing | segment_observation_gap | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1509 | 157.2267 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1509 | 1.9349 | 12.82x | pass |  |
| preprocessing | segment_observation_gap | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0513 | 15.6094 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0513 | 0.1330 | 2.60x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0567 | 15.6094 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0567 | 0.1330 | 2.35x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0175 | 15.8966 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0175 | 0.1330 | 7.61x | pass |  |
| preprocessing | segment_observation_gap | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0422 | 15.8966 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0422 | 0.1330 | 3.15x | pass |  |
| preprocessing | segment_observation_gap | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.0494 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 1.0494 | 15.8305 | 15.09x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.1062 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 1.1062 | 15.8305 | 14.31x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3300 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.3300 | 15.8305 | 47.97x | pass |  |
| preprocessing | segment_observation_gap | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3180 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.3180 | 15.8305 | 49.77x | pass |  |
| preprocessing | segment_observation_gap | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1186 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 1.1186 | 97.9928 | 87.60x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1193 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 1.1193 | 97.9928 | 87.55x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8318 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.8318 | 97.9928 | 117.81x | pass |  |
| preprocessing | segment_observation_gap | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6910 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.6910 | 97.9928 | 141.82x | pass |  |
| preprocessing | segment_observation_gap | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1232 | 145.4676 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1232 | 1.9247 | 15.62x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1878 | 145.4676 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1878 | 1.9247 | 10.25x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1033 | 155.4214 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1033 | 1.9247 | 18.63x | pass |  |
| preprocessing | segment_observation_gap | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1084 | 155.4214 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1084 | 1.9247 | 17.76x | pass |  |
| preprocessing | segment_observation_gap | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0189 | 15.4165 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0189 | 0.1375 | 7.28x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0231 | 15.4165 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0231 | 0.1375 | 5.95x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0165 | 15.9042 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0165 | 0.1375 | 8.31x | pass |  |
| preprocessing | segment_observation_gap | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0338 | 15.9042 | n/a | unverified |  |
| preprocessing | segment_observation_gap | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0338 | 0.1375 | 4.06x | pass |  |
| preprocessing | segment_observation_gap | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4410 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.4410 | 15.8450 | 35.93x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4713 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.4713 | 15.8450 | 33.62x | pass | threads1_reused |
| preprocessing | segment_observation_gap | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3004 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.3004 | 15.8450 | 52.74x | pass |  |
| preprocessing | segment_observation_gap | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2676 | n/a | n/a | unverified |  |
| preprocessing | segment_observation_gap | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2676 | 15.8450 | 59.21x | pass |  |
| preprocessing | segment_speed | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.8963 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.7339 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0576 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9104 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5667 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6277 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1741 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1969 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0659 | 51.8295 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0777 | 51.8295 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0242 | 53.1479 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0481 | 53.1479 | n/a | unverified |  |
| preprocessing | segment_speed | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3574 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3296 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3746 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3665 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9921 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9053 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9322 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7702 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2180 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3458 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1463 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1459 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0320 | 51.4493 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0366 | 51.4493 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0233 | 53.1418 | n/a | unverified |  |
| preprocessing | segment_speed | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0424 | 53.1418 | n/a | unverified |  |
| preprocessing | segment_speed | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7405 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8199 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3331 | n/a | n/a | unverified |  |
| preprocessing | segment_speed | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3331 | n/a | n/a | unverified |  |
| preprocessing | segment_stop | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.1676 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 4.1676 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.0133 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 4.0133 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1082 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 1.1082 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0047 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 1.0047 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4633 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.4633 | 80.4680 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5109 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.5109 | 80.4680 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1964 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1964 | 80.4680 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2110 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2110 | 80.4680 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0680 | 177.7012 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0680 | 3.0233 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0732 | 177.7012 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0732 | 3.0233 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0273 | 183.3370 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0273 | 3.0233 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0528 | 183.3370 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0528 | 3.0233 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.4270 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 1.4270 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.4883 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 1.4883 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4005 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.4005 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3799 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.3799 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.2889 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 2.2889 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.2270 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 2.2270 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9731 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 0.9731 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8676 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 0.8676 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3411 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.3411 | 80.1823 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2818 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.2818 | 80.1823 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1654 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1654 | 80.1823 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1645 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1645 | 80.1823 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0383 | 176.5618 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0383 | 2.9337 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0420 | 176.5618 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0420 | 2.9337 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0244 | 184.9333 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0244 | 2.9337 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0449 | 184.9333 | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0449 | 2.9337 | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8346 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.8346 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9279 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.9279 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) | threads1_reused |
| preprocessing | segment_stop | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3578 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.3578 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_stop | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3338 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | segment_stop | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.3338 | n/a | n/a | not equivalent (Splits at adjacent-point distance and labels stops by summed time) |  |
| preprocessing | segment_temporal | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 3.5638 | 232.8140 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 3.3464 | 232.8140 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 1.2553 | 230.2578 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.9803 | 230.2578 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3857 | 22.9075 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.5800 | 22.9075 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1754 | 24.4667 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1765 | 24.4667 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0631 | 2.8527 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0834 | 2.8527 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0237 | 2.9037 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0476 | 2.9037 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 1.2356 | 78.7238 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 1.2765 | 78.7238 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4498 | 79.8478 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3767 | 79.8478 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 1.4299 | 209.7645 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 1.3727 | 209.7645 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 1.1008 | 210.5111 | n/a | unverified |  |
| preprocessing | segment_temporal | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.8781 | 210.5111 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1516 | 21.5351 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2559 | 21.5351 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1392 | 23.5817 | n/a | unverified |  |
| preprocessing | segment_temporal | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1264 | 23.5817 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0251 | 2.7893 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0359 | 2.7893 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0210 | 2.8669 | n/a | unverified |  |
| preprocessing | segment_temporal | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0385 | 2.8669 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4892 | 71.6404 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.6107 | 71.6404 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3925 | 73.1115 | n/a | unverified |  |
| preprocessing | segment_temporal | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.3177 | 73.1115 | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.4905 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.7972 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2027 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6110 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4931 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6116 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1859 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2323 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0690 | 220.3735 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0832 | 220.3735 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0253 | 226.5954 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0499 | 226.5954 | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.4930 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6440 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4201 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.5409 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.7563 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.0082 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9747 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3371 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1975 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3047 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1311 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1764 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0280 | 221.4425 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0307 | 221.4425 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0217 | 226.9872 | n/a | unverified |  |
| preprocessing | segment_value_change | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0427 | 226.9872 | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6895 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8559 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3451 | n/a | n/a | unverified |  |
| preprocessing | segment_value_change | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4505 | n/a | n/a | unverified |  |
| preprocessing | simplify_douglas_peucker | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 7.4842 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 7.2901 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6321 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.5085 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.7858 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.8737 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3536 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3594 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1265 | 286.0313 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1394 | 286.0313 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0550 | 295.4587 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0757 | 295.4587 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.6019 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.6225 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6774 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6480 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 5.6728 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 5.6435 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.4959 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3919 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6327 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6762 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3122 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3272 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0938 | 289.0791 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0981 | 289.0791 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0529 | 295.1480 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0693 | 295.1480 | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9769 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.0276 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6390 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_douglas_peucker | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6179 | n/a | n/a | not equivalent (Planar tolerance in degrees) |  |
| preprocessing | simplify_max_distance | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 13.2708 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 13.1870 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9547 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.8458 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.8548 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.8675 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5543 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5734 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1330 | 60.0117 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1415 | 60.0117 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0561 | 61.8766 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0790 | 61.8766 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.6605 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.6745 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0723 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0528 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 11.4419 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 11.4011 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9275 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.8711 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.0630 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.1060 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5343 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5350 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0984 | 60.5466 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1073 | 60.5466 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0535 | 61.3634 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0720 | 61.3634 | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.0486 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.0745 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1197 | n/a | n/a | unverified |  |
| preprocessing | simplify_max_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0786 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.7907 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.6295 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1983 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0713 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.5259 | 252.0905 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.6326 | 252.0905 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2011 | 269.6683 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2037 | 269.6683 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0658 | 26.3505 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0849 | 26.3505 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0275 | 27.2626 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0500 | 27.2626 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.3494 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.3447 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4404 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3935 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.0001 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.9299 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0624 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9025 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2107 | 251.0968 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.2886 | 251.0968 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1764 | 263.8975 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1726 | 263.8975 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0329 | 26.1494 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0451 | 26.1494 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0247 | 26.9615 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0423 | 26.9615 | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.7447 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.7732 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3952 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_distance | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3517 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.9060 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.8197 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9964 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9469 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4076 | 94.2932 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.4900 | 94.2932 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1418 | 96.5028 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1569 | 96.5028 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0513 | 10.0981 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0862 | 10.0981 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0206 | 10.4132 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0432 | 10.4132 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.0521 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 1.0890 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3422 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3454 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1660 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1989 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8807 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7727 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1243 | 94.3104 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1508 | 94.3104 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1130 | 95.8682 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1174 | 95.8682 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0181 | 10.3582 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0251 | 10.3582 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0187 | 10.4093 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0378 | 10.4093 | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4255 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4529 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3138 | n/a | n/a | unverified |  |
| preprocessing | simplify_min_time_delta | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2986 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.8760 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.7175 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3134 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2054 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5527 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6077 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2379 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2434 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0812 | 203.6000 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.1020 | 203.6000 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0369 | 212.6181 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0580 | 212.6181 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.7083 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.7371 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.5083 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4966 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.0425 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.9633 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2214 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1173 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4278 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3932 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2136 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2128 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0512 | 201.2008 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0585 | 201.2008 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0344 | 212.9661 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0520 | 212.9661 | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1369 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.1227 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4686 | n/a | n/a | unverified |  |
| preprocessing | simplify_top_down_time_ratio | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4362 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 6.8929 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 7.0890 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.8775 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.8311 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.7597 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.7973 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4114 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3801 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0858 | 229.1946 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0936 | 229.1946 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0423 | 241.0913 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0459 | 241.0913 | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.5118 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.5756 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.0218 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.9934 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.0155 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.7823 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6206 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.5839 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4447 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.6964 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2983 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.2753 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0471 | 228.2923 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0574 | 228.2923 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0334 | 241.7635 | n/a | unverified |  |
| preprocessing | smooth_kalman | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0293 | 241.7635 | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.6402 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.4777 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6351 | n/a | n/a | unverified |  |
| preprocessing | smooth_kalman | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.6064 | n/a | n/a | unverified |  |
| preprocessing | stay_locations | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 3.9823 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 3.9823 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g182 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 3.9823 | 186.1463 | 46.74x | pass | output row count differs |
| preprocessing | stay_locations | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 4.0182 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 4.0182 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g182 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 4.0182 | 186.1463 | 46.33x | pass | output row count differs |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2384 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 1.2384 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.2384 | 195.5232 | 157.88x | pass | output row count differs |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.2214 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 1.2214 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g182 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.2214 | 195.5232 | 160.08x | pass | output row count differs |
| preprocessing | stay_locations | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.5162 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.5162 | 80.1402 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g20 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.5162 | 19.5956 | 37.96x | pass | output row count differs |
| preprocessing | stay_locations | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.4165 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.4165 | 80.1402 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g20 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4165 | 19.5956 | 47.05x | pass | output row count differs |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1698 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1698 | 80.1402 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1698 | 20.1476 | 118.69x | pass | output row count differs |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1661 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1661 | 80.1402 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g20 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1661 | 20.1476 | 121.32x | pass | output row count differs |
| preprocessing | stay_locations | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0707 | 169.3964 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0707 | 2.9327 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g5 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0707 | 2.0065 | 28.36x | pass |  |
| preprocessing | stay_locations | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0849 | 169.3964 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0849 | 2.9327 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g5 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0849 | 2.0065 | 23.65x | pass |  |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0277 | 175.7041 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0277 | 2.9327 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0277 | 2.0424 | 73.78x | pass |  |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0272 | 175.7041 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0272 | 2.9327 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g5 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0272 | 2.0424 | 75.16x | pass |  |
| preprocessing | stay_locations | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.3058 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 1.3058 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g60 | indexed | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.3058 | 65.3016 | 50.01x | pass | output row count differs |
| preprocessing | stay_locations | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.5909 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 1.5909 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g60 | indexed | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 1.5909 | 65.3016 | 41.05x | pass | output row count differs |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4634 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.4634 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4634 | 65.3818 | 141.10x | pass | output row count differs |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.4362 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.4362 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g60 | indexed | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.4362 | 65.3818 | 149.88x | pass | output row count differs |
| preprocessing | stay_locations | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 1.8880 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 1.8880 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g182 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 1.8880 | 177.2803 | 93.90x | pass | output row count differs |
| preprocessing | stay_locations | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 2.0222 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 2.0222 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g182 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 2.0222 | 177.2803 | 87.67x | pass | output row count differs |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7700 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / skipped | 0.7700 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7700 | 180.8722 | 234.89x | pass | output row count differs |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7847 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / skipped | 0.7847 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g182 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7847 | 180.8722 | 230.49x | pass | output row count differs |
| preprocessing | stay_locations | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3180 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.3180 | 80.7966 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g20 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3180 | 18.3358 | 57.65x | pass | output row count differs |
| preprocessing | stay_locations | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.3631 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.3631 | 80.7966 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g20 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3631 | 18.3358 | 50.50x | pass | output row count differs |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1416 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.1416 | 80.7966 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1416 | 19.3779 | 136.87x | pass | output row count differs |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / timeout | 0.1391 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.1391 | 80.7966 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g20 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.1391 | 19.3779 | 139.30x | pass | output row count differs |
| preprocessing | stay_locations | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0409 | 167.2004 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0409 | 3.0234 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g5 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0409 | 1.9215 | 46.99x | pass |  |
| preprocessing | stay_locations | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0496 | 167.2004 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0496 | 3.0234 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g5 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0496 | 1.9215 | 38.76x | pass |  |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0210 | 173.6096 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / ok | 0.0210 | 3.0234 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0210 | 1.9639 | 93.49x | pass |  |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / ok | 0.0236 | 173.6096 | n/a | fail (user sets differ) | output row count differs |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / ok | 0.0236 | 3.0234 | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g5 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.0236 | 1.9639 | 83.08x | pass |  |
| preprocessing | stay_locations | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.7241 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.7241 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g60 | presorted | 1 | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.7241 | 62.1256 | 85.79x | pass | output row count differs |
| preprocessing | stay_locations | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.8427 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.8427 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) | threads1_reused |
| preprocessing | stay_locations | g60 | presorted | 1 | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.8427 | 62.1256 | 73.72x | pass | output row count differs |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3158 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | pymove-3.0.1+eddae2ce | ok / timeout | 0.3158 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da pandas | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3158 | 62.3570 | 197.48x | pass | output row count differs |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | movingpandas-0.22.4+18dd2781 | ok / skipped | 0.3026 | n/a | n/a | fail (user sets differ) |  |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | pymove-3.0.1+eddae2ce | ok / timeout | 0.3026 | n/a | n/a | not equivalent (Labels points in stop segments instead of returning stay locations) |  |
| preprocessing | stay_locations | g60 | presorted | default | fastmob-0.3.4+7462b9da polars | scikit-mobility-1.3.1+84237334 | ok / ok | 0.3026 | 62.3570 | 206.10x | pass | output row count differs |

</details>

## Setup

- Intel(R) Xeon(R) Silver 4316 CPU @ 2.30GHz, 40 logical cores, governor `schedutil`.
- Libraries include fastmob 0.3.4, humobi 0.1.17, movingpandas 0.22.4, ptrail 1.0, pymove 3.0.1, skmob 1.3.1, trackintel 1.4.2, tracktable 1.7.3, transbigdata 0.5.3.
- Exported with harness commit `abfe47a+dirty`.
- [Methodology](../METHODOLOGY.md)
- Case, comparison, and iteration CSVs are in the host directories.
