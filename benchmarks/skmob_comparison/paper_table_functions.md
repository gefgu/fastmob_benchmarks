# Per-function results: fastmob vs scikit-mobility (Xeon Silver 4316)

Companion to `paper_table.tex` — this file breaks the table's aggregated
(mean±SD) cells back down into the individual functions/attacks/metrics that
feed each one, with raw average times, per-backend speedup, and per-backend
memory reduction. See `paper_table_notes.md` for methodology caveats (which
suites use the fair genuinely-different-data-order Indexed/Presorted split vs.
the older data-invariant one, the privacy memory-reduction uncertainty, etc.).

## Preprocessing

### Brightkite (4M records) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 83.923 | 0.4560 | 0.1965 | 184.1x | 427.1x | n/a | 1.4% |
| `compress` | 130.998 | 0.2624 | 0.2680 | 499.3x | 488.8x | 100.0% | 54.8% |
| `stay_locations` | 199.284 | 0.1991 | 0.2920 | 1001.1x | 682.6x | 98.6% | 61.5% |
| `cluster` | 177.360 | 3.291 | 0.2921 | 53.9x | 607.2x | 54.7% | 33.4% |

### Brightkite (4M records) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 83.923 | 0.4505 | 0.1781 | 186.3x | 471.3x | n/a | 9.7% |
| `compress` | 130.998 | 0.2559 | 0.2421 | 511.8x | 541.2x | n/a | 55.9% |
| `stay_locations` | 199.284 | 0.1989 | 0.2099 | 1001.7x | 949.5x | 99.6% | 60.5% |
| `cluster` | 177.360 | 3.342 | 0.2634 | 53.1x | 673.2x | 54.7% | 28.3% |

### GeoLife (full) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 294.020 | 2.863 | 1.017 | 102.7x | 289.2x | n/a | 0.0% |
| `compress` | 213.725 | 0.9808 | 0.6539 | 217.9x | 326.9x | n/a | 0.0% |
| `stay_locations` | 234.795 | 1.354 | 0.7978 | 173.4x | 294.3x | 99.9% | 0.0% |
| `cluster` | n/a | 17.006 | 1.245 | n/a | n/a | n/a | n/a |

### GeoLife (full) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 294.020 | 2.290 | 0.9482 | 128.4x | 310.1x | 95.9% | 0.0% |
| `compress` | 213.725 | 0.9655 | 0.6806 | 221.4x | 314.0x | 89.9% | 0.0% |
| `stay_locations` | 234.795 | 1.623 | 0.7973 | 144.7x | 294.5x | n/a | 0.0% |
| `cluster` | n/a | 17.167 | 1.242 | n/a | n/a | n/a | n/a |

## Measures — Individual

Brightkite-4M uses the fair methodology (genuinely unsorted vs. genuinely
sorted input CSV, both libraries). GeoLife-full still uses the older
data-invariant `--order` (same on-disk file both rows, kwarg-only where
still supported) — see `paper_table_notes.md`.

### Brightkite (4M records, fair Indexed/Presorted) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 31.425 | 0.2686 | 0.2661 | 117.0x | 118.1x | 100.0% | 13.5% |
| `home_location` | 44.726 | 0.3651 | 0.2671 | 122.5x | 167.5x | 90.2% | 0.0% |
| `jump_lengths` | 31.685 | 0.2678 | 0.1724 | 118.3x | 183.8x | 99.2% | 0.0% |
| `k_radius_of_gyration` | 88.491 | 0.3250 | 0.2794 | 272.3x | 316.7x | 99.3% | 0.0% |
| `radius_of_gyration` | 25.814 | 0.4032 | 0.3707 | 64.0x | 69.6x | 100.0% | 0.0% |
| `max_distance_from_home` | 104.709 | 0.4616 | 0.3143 | 226.9x | 333.2x | 100.0% | 0.0% |
| `maximum_distance` | 31.610 | 0.2342 | 0.2587 | 134.9x | 122.2x | 100.0% | 19.1% |
| `number_of_locations` | 29.366 | 0.2717 | 0.2497 | 108.1x | 117.6x | 99.4% | 42.2% |
| `number_of_visits` | 2.896 | 0.2894 | 0.2408 | 10.0x | 12.0x | 100.0% | 25.2% |
| `waiting_times` | 14.508 | 0.3284 | 0.2793 | 44.2x | 51.9x | 68.4% | 0.0% |
| `random_entropy` | 28.566 | 0.1361 | 0.1055 | 210.0x | 270.7x | 100.0% | 100.0% |
| `uncorrelated_entropy` | 36.856 | 0.1376 | 0.1328 | 267.9x | 277.6x | 100.0% | 100.0% |
| `location_frequency` | 36.803 | 0.2952 | 0.2667 | 124.7x | 138.0x | 100.0% | 51.6% |
| `frequency_rank` | 61.764 | 0.2885 | 0.2391 | 214.1x | 258.3x | 99.7% | 31.7% |
| `recency_rank` | 46.116 | 0.2876 | 0.2755 | 160.3x | 167.4x | 100.0% | 15.1% |
| `individual_mobility_network` | 43.491 | 0.4590 | 0.2586 | 94.7x | 168.2x | 0.0% | 8.1% |

### Brightkite (4M records, fair Indexed/Presorted) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 29.331 | 0.0527 | 0.0366 | 556.4x | 800.7x | 100.0% | 99.8% |
| `home_location` | 44.720 | 0.1611 | 0.0477 | 277.7x | 937.7x | 77.8% | 100.0% |
| `jump_lengths` | 28.477 | 0.0692 | 0.0365 | 411.5x | 779.8x | 100.0% | 100.0% |
| `k_radius_of_gyration` | 91.543 | 0.0777 | 0.0580 | 1178.1x | 1577.7x | 99.4% | 97.9% |
| `radius_of_gyration` | 25.176 | 0.0475 | 0.0323 | 529.5x | 780.4x | 100.0% | 100.0% |
| `max_distance_from_home` | 109.139 | 0.1778 | 0.0608 | 614.0x | 1794.9x | 85.3% | 100.0% |
| `maximum_distance` | 29.158 | 0.0554 | 0.0322 | 526.0x | 904.1x | 100.0% | 100.0% |
| `number_of_locations` | 26.797 | 0.0328 | 0.0315 | 818.0x | 851.6x | 73.3% | 99.7% |
| `number_of_visits` | 2.475 | 0.0364 | 0.0323 | 67.9x | 76.7x | 99.4% | 100.0% |
| `waiting_times` | 13.631 | 0.0563 | 0.0602 | 242.2x | 226.5x | 99.9% | 82.7% |
| `random_entropy` | 28.273 | 0.1263 | 0.1046 | 223.9x | 270.3x | 100.0% | 100.0% |
| `uncorrelated_entropy` | 37.361 | 0.1220 | 0.0931 | 306.3x | 401.2x | 96.5% | 100.0% |
| `location_frequency` | 36.166 | 0.0633 | 0.0601 | 571.5x | 601.9x | 96.8% | 100.0% |
| `frequency_rank` | 57.971 | 0.0559 | 0.0621 | 1037.8x | 933.9x | 100.0% | 100.0% |
| `recency_rank` | 42.113 | 0.0764 | 0.0833 | 551.1x | 505.4x | 83.9% | 99.8% |
| `individual_mobility_network` | 43.476 | 0.2711 | 0.0924 | 160.4x | 470.7x | 0.0% | 55.0% |

### GeoLife (full, data-invariant order) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 110.027 | 0.3471 | 0.2098 | 317.0x | 524.4x | n/a | n/a |
| `home_location` | 11.098 | 1.126 | 0.3463 | 9.9x | 32.1x | n/a | n/a |
| `jump_lengths` | 116.339 | 0.3437 | 0.1940 | 338.4x | 599.7x | 26.2% | 99.1% |
| `k_radius_of_gyration` | 29.520 | 1.992 | 1.335 | 14.8x | 22.1x | 0.0% | 0.0% |
| `radius_of_gyration` | 99.964 | 0.3024 | 0.1733 | 330.6x | 577.0x | 0.0% | 100.0% |
| `max_distance_from_home` | 84.688 | 1.223 | 0.4184 | 69.2x | 202.4x | 0.0% | 0.0% |
| `maximum_distance` | 136.629 | 0.3616 | 0.2202 | 377.9x | 620.6x | n/a | n/a |
| `number_of_locations` | 245.067 | 0.2785 | 0.2310 | 880.0x | 1061.0x | 99.4% | 100.0% |
| `number_of_visits` | 2.591 | 0.1965 | 0.0989 | 13.2x | 26.2x | 0.0% | 0.0% |
| `waiting_times` | 4.292 | 0.5573 | 0.2828 | 7.7x | 15.2x | 100.0% | 98.1% |
| `random_entropy` | 253.543 | 0.8385 | 0.8215 | 302.4x | 308.6x | 100.0% | 80.3% |
| `uncorrelated_entropy` | 269.237 | 0.9065 | 0.8853 | 297.0x | 304.1x | 100.0% | 65.9% |
| `location_frequency` | 26.547 | 1.584 | 1.234 | 16.8x | 21.5x | 0.0% | 0.0% |
| `frequency_rank` | 21.735 | 1.212 | 1.105 | 17.9x | 19.7x | 0.0% | 0.0% |
| `recency_rank` | 17.273 | 1.034 | 0.9844 | 16.7x | 17.5x | 0.0% | 0.0% |
| `individual_mobility_network` | 208.200 | 3.107 | 1.248 | 67.0x | 166.9x | 0.0% | 18.8% |

### GeoLife (full, data-invariant order) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 110.027 | 0.3552 | 0.2400 | 309.8x | 458.4x | n/a | n/a |
| `home_location` | 11.098 | 0.8949 | 0.3078 | 12.4x | 36.1x | n/a | n/a |
| `jump_lengths` | 116.339 | 0.3466 | 0.1894 | 335.6x | 614.1x | 100.0% | 100.0% |
| `k_radius_of_gyration` | 29.520 | 1.937 | 1.340 | 15.2x | 22.0x | 0.0% | 0.0% |
| `radius_of_gyration` | 99.964 | 0.3132 | 0.1870 | 319.2x | 534.7x | 0.0% | 100.0% |
| `max_distance_from_home` | 84.688 | 1.254 | 0.4205 | 67.5x | 201.4x | 0.0% | 0.0% |
| `maximum_distance` | 136.629 | 0.3561 | 0.2252 | 383.7x | 606.7x | n/a | n/a |
| `number_of_locations` | 245.067 | 0.2990 | 0.2398 | 819.7x | 1021.8x | 95.3% | 100.0% |
| `number_of_visits` | 2.591 | 0.1521 | 0.1082 | 17.0x | 23.9x | 100.0% | 0.0% |
| `waiting_times` | 4.292 | 0.6351 | 0.2868 | 6.8x | 15.0x | 99.8% | 100.0% |
| `random_entropy` | 253.543 | 0.8265 | 0.8148 | 306.8x | 311.2x | 100.0% | 92.5% |
| `uncorrelated_entropy` | 269.237 | 0.9041 | 0.8726 | 297.8x | 308.5x | 92.3% | 64.9% |
| `location_frequency` | 26.547 | 1.404 | 1.270 | 18.9x | 20.9x | 0.0% | 0.0% |
| `frequency_rank` | 21.735 | 1.471 | 1.136 | 14.8x | 19.1x | 0.0% | 0.0% |
| `recency_rank` | 17.273 | 0.9376 | 0.9387 | 18.4x | 18.4x | 0.0% | 0.0% |
| `individual_mobility_network` | 208.200 | 3.238 | 1.297 | 64.3x | 160.6x | 0.0% | 16.4% |

## Measures — Collective

Both datasets use the data-invariant `--order` methodology (collective ops
have no `presorted` kwarg at all; skmob baseline is the same checkpoint for
both rows) — see `paper_table_notes.md`.

### Brightkite (4M records) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 14.166 | 0.1185 | 0.0924 | 119.5x | 153.3x | 100.0% | 100.0% |
| `visits_per_location` | 0.8165 | 1.617 | 0.0510 | 0.5x | 16.0x | 100.0% | 0.0% |
| `homes_per_location` | 38.452 | 0.1216 | 0.0696 | 316.1x | 552.8x | 100.0% | 100.0% |
| `visits_per_time_unit` | 0.9130 | 0.4105 | 0.0566 | 2.2x | 16.1x | 79.9% | 99.9% |
| `random_location_entropy` | 159.969 | 0.9287 | 0.0976 | 172.3x | 1639.5x | 100.0% | 0.0% |
| `uncorrelated_location_entropy` | 315.578 | 1.176 | 0.2070 | 268.3x | 1524.7x | 100.0% | 0.0% |

### Brightkite (4M records) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 14.166 | 0.1176 | 0.1013 | 120.5x | 139.9x | 92.7% | 98.2% |
| `visits_per_location` | 0.8165 | 0.8957 | 0.0507 | 0.9x | 16.1x | 99.4% | 0.0% |
| `homes_per_location` | 38.452 | 0.1247 | 0.0643 | 308.3x | 598.3x | 100.0% | 99.7% |
| `visits_per_time_unit` | 0.9130 | 0.3782 | 0.0544 | 2.4x | 16.8x | 84.8% | 100.0% |
| `random_location_entropy` | 159.969 | 0.8611 | 0.1065 | 185.8x | 1502.2x | 95.5% | 0.1% |
| `uncorrelated_location_entropy` | 315.578 | 1.125 | 0.2046 | 280.6x | 1542.5x | 95.1% | 0.0% |

### GeoLife (full) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 2.805 | 1.359 | 0.6091 | 2.1x | 4.6x | 0.0% | 0.0% |
| `visits_per_location` | 32.094 | 4.957 | 0.1922 | 6.5x | 167.0x | 100.0% | 25.8% |
| `homes_per_location` | 11.629 | 1.205 | 0.4401 | 9.6x | 26.4x | n/a | n/a |
| `visits_per_time_unit` | 5.312 | 2.751 | 0.1958 | 1.9x | 27.1x | 0.0% | 100.0% |
| `random_location_entropy` | n/a | 27.703 | 2.458 | n/a | n/a | n/a | n/a |
| `uncorrelated_location_entropy` | n/a | 42.334 | 5.961 | n/a | n/a | n/a | n/a |

*skmob timed out on: `random_location_entropy`, `uncorrelated_location_entropy` (excluded from `paper_table.tex`'s n for this row).*

### GeoLife (full) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 2.805 | 1.297 | 0.6075 | 2.2x | 4.6x | 0.0% | 0.0% |
| `visits_per_location` | 32.094 | 4.948 | 0.1888 | 6.5x | 170.0x | 99.7% | 100.0% |
| `homes_per_location` | 11.629 | 1.119 | 0.4357 | 10.4x | 26.7x | n/a | n/a |
| `visits_per_time_unit` | 5.312 | 2.770 | 0.2275 | 1.9x | 23.3x | 100.0% | 100.0% |
| `random_location_entropy` | n/a | 27.927 | 2.420 | n/a | n/a | n/a | n/a |
| `uncorrelated_location_entropy` | n/a | 43.382 | 5.956 | n/a | n/a | n/a | n/a |

*skmob timed out on: `random_location_entropy`, `uncorrelated_location_entropy` (excluded from `paper_table.tex`'s n for this row).*

## Privacy (Toy, 690 rows)

Memory reduction here uses each attack's better-performing fastmob backend
compared against skmob (see `paper_table_notes.md` — the original per-backend
memory methodology could not be reverse-engineered, so pandas/polars mem.
reduction columns below are intentionally identical per row).

### Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `location_kl2` | 868.851 | 0.0124 | 0.0113 | 69876.6x | 76689.4x | 0.0% | 0.0% |
| `location_sequence_kl2` | 151.389 | 0.0148 | 0.0116 | 10207.5x | 13032.6x | 19.9% | 19.7% |
| `location_time_kl2` | 914.387 | 0.0274 | 0.0137 | 33370.3x | 66506.1x | 28.4% | 28.4% |
| `unique_location_kl2` | 240.079 | 0.0153 | 0.0128 | 15685.9x | 18755.6x | 19.1% | 18.9% |
| `location_frequency_kl2` | 300.516 | 0.0160 | 0.0124 | 18725.6x | 24288.7x | 19.3% | 19.1% |
| `location_probability_kl2` | 234.961 | 0.0150 | 0.0118 | 15666.0x | 19895.7x | 12.8% | 12.7% |
| `location_proportion_kl2` | 346.118 | 0.0188 | 0.0154 | 18405.0x | 22412.3x | 19.1% | 18.9% |
| `home_work` | 66.523 | 0.0124 | 0.0094 | 5365.9x | 7104.7x | 20.7% | 20.5% |

### Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `location_kl2` | 868.352 | 0.0136 | 0.0118 | 63905.5x | 73697.6x | 41.7% | 0.0% |
| `location_sequence_kl2` | 151.243 | 0.0141 | 0.0112 | 10752.6x | 13491.8x | 19.9% | 19.7% |
| `location_time_kl2` | 914.984 | 0.0280 | 0.0140 | 32712.7x | 65354.7x | 28.5% | 28.4% |
| `unique_location_kl2` | 240.450 | 0.0156 | 0.0127 | 15391.2x | 18876.0x | 19.1% | 18.9% |
| `location_frequency_kl2` | 301.204 | 0.0158 | 0.0121 | 19118.1x | 24793.0x | 19.3% | 19.1% |
| `location_probability_kl2` | 235.474 | 0.0150 | 0.0122 | 15712.0x | 19317.6x | 12.8% | 12.7% |
| `location_proportion_kl2` | 346.353 | 0.0178 | 0.0154 | 19426.3x | 22459.0x | 19.1% | 18.9% |
| `home_work` | 66.527 | 0.0123 | 0.0096 | 5399.4x | 6913.1x | 20.7% | 20.5% |

## Generative Models (10k locations/agents)

No pandas/polars split — this suite has a single fastmob code path per metric.

| Function | skmob avg (s) | fastmob avg (s) | Speedup | Mem. reduction |
|---|---|---|---|---|
| `gravity_flows` | 163.652 | 17.378 | 9.4x | 0.4% |
| `radiation_flows` | 289.250 | 2.044 | 141.5x | 71.8% |
| `epr_10000a` | 1158.685 | 6.577 | 176.2x | 96.9% |
| `density_epr_10000a` | 1174.988 | 6.504 | 180.7x | 96.9% |
| `spatial_epr_10000a` | 1176.802 | 7.119 | 165.3x | 96.9% |
