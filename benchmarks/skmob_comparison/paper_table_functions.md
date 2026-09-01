# Per-function results: fastmob vs scikit-mobility

Companion to `paper_table.tex` — this file breaks the table's aggregated
(mean±SD) cells back down into the individual functions/attacks/metrics that
feed each one, with raw average times, per-backend speedup, and per-backend
memory reduction. See `paper_table_notes.md` for methodology caveats (which
suites use the fair genuinely-different-data-order Indexed/Presorted split vs.
the older data-invariant one, the privacy memory-reduction uncertainty, etc.).

# Xeon Silver 4316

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

# Ryzen 9 9950X3D
## Preprocessing

### Brightkite (4M records) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 38.4285 | 0.2437 | 0.1157 | 157.7x | 332.2x | 100.0% | 18.1% |
| `compress` | 57.6795 | 0.2858 | 0.3075 | 201.8x | 187.6x | 99.8% | 51.6% |
| `stay_locations` | 80.4826 | 0.2036 | 0.1778 | 395.3x | 452.6x | 95.0% | 46.5% |
| `cluster` | 88.4945 | 2.2093 | 0.2158 | 40.1x | 410.1x | 44.6% | 9.5% |

### Brightkite (4M records) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 37.4652 | 0.2006 | 0.0869 | 186.7x | 431.3x | 99.9% | 20.8% |
| `compress` | 57.4648 | 0.1239 | 0.1220 | 463.9x | 471.1x | 100.0% | 57.8% |
| `stay_locations` | 80.2417 | 0.1628 | 0.1249 | 493.0x | 642.6x | 94.6% | 48.0% |
| `cluster` | 81.2091 | 1.6351 | 0.1510 | 49.7x | 537.8x | 45.2% | 13.7% |

### GeoLife (full) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 162.6598 | 1.9344 | 0.9553 | 84.1x | 170.3x | 99.9% | 0.0% |
| `compress` | 84.5889 | 1.3229 | 1.1180 | 63.9x | 75.7x | 100.0% | 0.0% |
| `stay_locations` | 106.0834 | 1.2929 | 0.9922 | 82.1x | 106.9x | 100.0% | 0.0% |

### GeoLife (full) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 139.7161 | 1.4172 | 0.4950 | 98.6x | 282.3x | 100.0% | 0.0% |
| `compress` | 79.2569 | 0.6573 | 0.4063 | 120.6x | 195.1x | 99.9% | 0.0% |
| `stay_locations` | 95.0570 | 0.8090 | 0.5330 | 117.5x | 178.3x | 100.0% | 0.0% |
## Measures — Individual

### Brightkite (4M records) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 11.7244 | 0.2099 | 0.2275 | 55.9x | 51.5x | 75.5% | 34.6% |
| `home_location` | 15.8847 | 0.1931 | 0.1117 | 82.3x | 142.2x | 74.0% | 38.8% |
| `jump_lengths` | 11.8754 | 0.1038 | 0.0832 | 114.4x | 142.7x | 95.9% | 28.1% |
| `k_radius_of_gyration` | 36.2242 | 0.1227 | 0.1091 | 295.2x | 332.2x | 83.3% | 11.9% |
| `radius_of_gyration` | 9.5568 | 0.1506 | 0.1530 | 63.5x | 62.5x | 54.6% | 0.0% |
| `max_distance_from_home` | 43.3409 | 0.2079 | 0.1287 | 208.5x | 336.7x | 67.6% | 28.2% |
| `maximum_distance` | 11.9596 | 0.0969 | 0.0938 | 123.4x | 127.5x | 100.0% | 54.5% |
| `number_of_locations` | 10.6218 | 0.0907 | 0.0888 | 117.1x | 119.7x | 99.6% | 78.6% |
| `number_of_visits` | 0.9170 | 0.0864 | 0.0864 | 10.6x | 10.6x | 99.2% | 54.1% |
| `waiting_times` | 5.1944 | 0.1221 | 0.1117 | 42.5x | 46.5x | 47.1% | 0.0% |
| `random_entropy` | 10.9530 | 0.0531 | 0.0544 | 206.4x | 201.5x | 100.0% | 97.4% |
| `uncorrelated_entropy` | 13.4716 | 0.0518 | 0.0480 | 260.2x | 280.7x | 99.3% | 100.0% |
| `location_frequency` | 14.3437 | 0.1048 | 0.0977 | 136.9x | 146.7x | 100.0% | 59.4% |
| `frequency_rank` | 21.8835 | 0.0990 | 0.0975 | 221.0x | 224.5x | 100.0% | 40.0% |
| `recency_rank` | 16.4552 | 0.1048 | 0.1038 | 157.0x | 158.5x | 100.0% | 39.5% |
| `individual_mobility_network` | 17.3398 | 0.2309 | 0.0994 | 75.1x | 174.4x | 0.0% | 8.6% |

### Brightkite (4M records) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 10.8417 | 0.0590 | 0.0453 | 183.7x | 239.4x | 100.0% | 100.0% |
| `home_location` | 15.5935 | 0.1399 | 0.0561 | 111.5x | 277.8x | 99.0% | 100.0% |
| `jump_lengths` | 10.9278 | 0.0633 | 0.0542 | 172.5x | 201.7x | 100.0% | 63.2% |
| `k_radius_of_gyration` | 35.5847 | 0.0831 | 0.0574 | 428.1x | 619.6x | 100.0% | 74.2% |
| `radius_of_gyration` | 9.0646 | 0.0584 | 0.0558 | 155.3x | 162.4x | 99.9% | 67.2% |
| `max_distance_from_home` | 43.3926 | 0.1485 | 0.0685 | 292.1x | 633.3x | 99.7% | 100.0% |
| `maximum_distance` | 11.2195 | 0.0583 | 0.0453 | 192.5x | 247.9x | 99.9% | 100.0% |
| `number_of_locations` | 10.4877 | 0.0412 | 0.0403 | 254.3x | 260.2x | 100.0% | 100.0% |
| `number_of_visits` | 0.7033 | 0.0395 | 0.0377 | 17.8x | 18.7x | 99.3% | 100.0% |
| `waiting_times` | 4.7906 | 0.0869 | 0.0599 | 55.1x | 80.0x | 99.5% | 30.8% |
| `random_entropy` | 10.0347 | 0.0416 | 0.0402 | 241.2x | 249.5x | 99.7% | 90.9% |
| `uncorrelated_entropy` | 13.1911 | 0.0387 | 0.0373 | 341.1x | 353.5x | 99.7% | 99.8% |
| `location_frequency` | 13.6835 | 0.0482 | 0.0434 | 283.7x | 315.4x | 99.6% | 93.0% |
| `frequency_rank` | 21.7102 | 0.0489 | 0.0430 | 444.1x | 505.4x | 100.0% | 83.2% |
| `recency_rank` | 17.0464 | 0.0666 | 0.0587 | 255.8x | 290.4x | 100.0% | 71.5% |
| `individual_mobility_network` | 15.0373 | 0.1533 | 0.0461 | 98.1x | 326.3x | 0.0% | 73.5% |

### GeoLife (full) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 37.4528 | 0.7892 | 0.7186 | 47.5x | 52.1x | 100.0% | 0.0% |
| `home_location` | 6.9657 | 1.0744 | 0.7788 | 6.5x | 8.9x | n/a | n/a |
| `jump_lengths` | 39.7859 | 0.6027 | 0.5712 | 66.0x | 69.7x | 0.0% | 0.0% |
| `k_radius_of_gyration` | 17.3278 | 1.5616 | 1.4767 | 11.1x | 11.7x | 0.0% | 0.0% |
| `radius_of_gyration` | 33.3514 | 0.8745 | 0.8513 | 38.1x | 39.2x | n/a | n/a |
| `max_distance_from_home` | 35.6050 | 1.2348 | 0.9696 | 28.8x | 36.7x | n/a | n/a |
| `maximum_distance` | 38.0831 | 0.7628 | 0.7350 | 49.9x | 51.8x | 0.0% | 0.0% |
| `number_of_locations` | 280.0977 | 0.5966 | 0.5699 | 469.5x | 491.4x | 100.0% | 48.4% |
| `number_of_visits` | 2.1609 | 0.4428 | 0.3930 | 4.9x | 5.5x | 0.0% | 100.0% |
| `waiting_times` | 4.8763 | 0.7236 | 0.6106 | 6.7x | 8.0x | n/a | n/a |
| `random_entropy` | 162.6327 | 0.4180 | 0.4098 | 389.1x | 396.8x | 93.2% | 88.9% |
| `uncorrelated_entropy` | 159.9564 | 0.8907 | 0.7663 | 179.6x | 208.7x | 100.0% | 61.2% |
| `location_frequency` | 10.6597 | 1.8909 | 1.6607 | 5.6x | 6.4x | 0.0% | 0.0% |
| `frequency_rank` | 8.7921 | 1.8990 | 1.0662 | 4.6x | 8.2x | 0.0% | 0.0% |
| `recency_rank` | 10.4759 | 1.0017 | 0.9152 | 10.5x | 11.4x | 0.0% | 0.0% |
| `individual_mobility_network` | 83.5166 | 2.0164 | 1.2628 | 41.4x | 66.1x | 0.0% | 0.0% |

### GeoLife (full) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 32.5731 | 0.1744 | 0.1421 | 186.8x | 229.2x | 100.0% | 100.0% |
| `home_location` | 6.6081 | 0.4936 | 0.2217 | 13.4x | 29.8x | 82.4% | 0.0% |
| `jump_lengths` | 32.9873 | 0.1810 | 0.1471 | 182.3x | 224.2x | n/a | n/a |
| `k_radius_of_gyration` | 10.8951 | 1.1429 | 1.0213 | 9.5x | 10.7x | 0.0% | 0.0% |
| `radius_of_gyration` | 30.8801 | 0.1349 | 0.1182 | 229.0x | 261.3x | n/a | n/a |
| `max_distance_from_home` | 30.5657 | 0.5516 | 0.2829 | 55.4x | 108.1x | 98.1% | 0.0% |
| `maximum_distance` | 32.7761 | 0.1747 | 0.1394 | 187.6x | 235.2x | 0.0% | 96.7% |
| `number_of_locations` | 134.3653 | 0.1878 | 0.1779 | 715.6x | 755.3x | 100.0% | 93.9% |
| `number_of_visits` | 0.7556 | 0.0832 | 0.0654 | 9.1x | 11.6x | 100.0% | 100.0% |
| `waiting_times` | 1.4760 | 0.2655 | 0.1390 | 5.6x | 10.6x | 23.8% | 100.0% |
| `random_entropy` | 104.3015 | 0.3059 | 0.2939 | 341.0x | 354.9x | 100.0% | 89.4% |
| `uncorrelated_entropy` | 117.9483 | 0.3925 | 0.3916 | 300.5x | 301.2x | 100.0% | 68.9% |
| `location_frequency` | 9.0169 | 0.8457 | 0.7562 | 10.7x | 11.9x | 0.0% | 0.0% |
| `frequency_rank` | 6.4470 | 0.7967 | 0.7061 | 8.1x | 9.1x | 0.0% | 0.0% |
| `recency_rank` | 5.3888 | 0.5824 | 0.4919 | 9.3x | 11.0x | 9.5% | 0.0% |
| `individual_mobility_network` | 86.9493 | 1.5780 | 0.8505 | 55.1x | 102.2x | 0.0% | 18.8% |
## Measures — Collective

### Brightkite (4M records) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 6.1021 | 0.0704 | 0.0425 | 86.6x | 143.7x | 99.9% | 100.0% |
| `visits_per_location` | 0.3961 | 1.1197 | 0.0791 | 0.4x | 5.0x | 100.0% | 0.0% |
| `homes_per_location` | 15.9354 | 0.1168 | 0.0456 | 136.4x | 349.1x | 99.4% | 100.0% |
| `visits_per_time_unit` | 0.9689 | 0.2380 | 0.0473 | 4.1x | 20.5x | 100.0% | 28.5% |
| `random_location_entropy` | 62.8047 | 0.5382 | 0.1222 | 116.7x | 513.8x | 100.0% | 0.0% |
| `uncorrelated_location_entropy` | 118.2482 | 0.6830 | 0.1894 | 173.1x | 624.4x | 100.0% | 0.0% |

### Brightkite (4M records) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 5.5414 | 0.0688 | 0.0471 | 80.6x | 117.6x | 100.0% | 96.3% |
| `visits_per_location` | 0.4568 | 0.4518 | 0.0743 | 1.0x | 6.1x | 99.6% | 0.0% |
| `homes_per_location` | 15.8276 | 0.1137 | 0.0463 | 139.2x | 342.1x | 98.8% | 100.0% |
| `visits_per_time_unit` | 0.4924 | 0.1480 | 0.0425 | 3.3x | 11.6x | 99.6% | 84.5% |
| `random_location_entropy` | 62.7685 | 0.4462 | 0.1139 | 140.7x | 551.0x | 100.0% | 0.0% |
| `uncorrelated_location_entropy` | 119.6325 | 0.5903 | 0.1859 | 202.7x | 643.6x | 100.0% | 0.0% |

### GeoLife (full) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 2.4440 | 0.4797 | 0.2415 | 5.1x | 10.1x | 100.0% | 100.0% |
| `visits_per_location` | 13.5460 | 7.0236 | 0.2904 | 1.9x | 46.6x | 98.4% | 100.0% |
| `homes_per_location` | 5.0047 | 0.5215 | 0.2362 | 9.6x | 21.2x | n/a | n/a |
| `visits_per_time_unit` | 7.0253 | 1.9579 | 0.0803 | 3.6x | 87.5x | 100.0% | 100.0% |
| `random_location_entropy` | 2314.4849 | 17.7000 | 2.4075 | 130.8x | 961.3x | n/a | n/a |
| `uncorrelated_location_entropy` | 4456.3302 | 26.1031 | 6.0291 | 170.7x | 739.1x | n/a | n/a |

### GeoLife (full) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 0.8606 | 0.4805 | 0.2510 | 1.8x | 3.4x | n/a | n/a |
| `visits_per_location` | 12.2236 | 2.4541 | 0.3021 | 5.0x | 40.5x | 99.8% | 98.2% |
| `homes_per_location` | 2.8520 | 0.5402 | 0.2491 | 5.3x | 11.4x | n/a | n/a |
| `visits_per_time_unit` | 1.6332 | 1.3400 | 0.0920 | 1.2x | 17.8x | 100.0% | 0.0% |
| `random_location_entropy` | 2367.4826 | 17.1528 | 2.4767 | 138.0x | 955.9x | n/a | n/a |
| `uncorrelated_location_entropy` | 4493.2427 | 26.4390 | 6.0654 | 170.0x | 740.8x | n/a | n/a |

*`random_location_entropy`/`uncorrelated_location_entropy` measured overnight 2026-08-25/26 with a 25200s timeout and `--iterations 1` (real measurements, not extrapolated), replacing the earlier 5400s-timeout exclusion -- see paper_table_notes.md.*

## Privacy (Toy, 690 rows)

### Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `home_work` | 20.4820 | 0.0020 | 0.0015 | 10319.2x | 13430.8x | 8.6% | 8.6% |
| `location_frequency_kl2` | 103.5455 | 0.0023 | 0.0021 | 45204.7x | 48446.7x | 4.5% | 4.5% |
| `location_kl2` | 372.6735 | 0.0030 | 0.0032 | 122316.5x | 117780.8x | 0.0% | 0.0% |
| `location_probability_kl2` | 97.9269 | 0.0021 | 0.0018 | 46959.2x | 54567.0x | 0.5% | 0.5% |
| `location_proportion_kl2` | 124.9739 | 0.0029 | 0.0022 | 42479.3x | 56110.4x | 4.7% | 4.7% |
| `location_sequence_kl2` | 40.7623 | 0.0030 | 0.0022 | 13706.1x | 18204.8x | 1.3% | 1.3% |
| `location_time_kl2` | 289.2150 | 0.0041 | 0.0029 | 70325.8x | 99568.1x | 10.1% | 10.1% |
| `unique_location_kl2` | 72.0966 | 0.0026 | 0.0026 | 27924.5x | 28219.8x | 4.1% | 4.1% |

### Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `home_work` | 21.2591 | 0.0024 | 0.0021 | 8818.2x | 10153.1x | n/a | n/a |
| `location_frequency_kl2` | 106.7397 | 0.0028 | 0.0026 | 38812.1x | 40729.4x | n/a | n/a |
| `location_kl2` | 294.9862 | 0.0024 | 0.0026 | 122631.1x | 111387.3x | n/a | n/a |
| `location_probability_kl2` | 99.7325 | 0.0028 | 0.0026 | 35913.1x | 38964.8x | n/a | n/a |
| `location_proportion_kl2` | 126.6607 | 0.0032 | 0.0031 | 39972.1x | 40848.8x | n/a | n/a |
| `location_sequence_kl2` | 38.2898 | 0.0028 | 0.0026 | 13702.5x | 14805.3x | n/a | n/a |
| `location_time_kl2` | 282.6816 | 0.0044 | 0.0029 | 64234.3x | 97181.0x | n/a | n/a |
| `unique_location_kl2` | 71.5933 | 0.0027 | 0.0025 | 26221.7x | 28386.0x | n/a | n/a |

## Generative Models (10k locations/agents)

No pandas/polars split — this suite has a single fastmob code path per metric.

| Function | skmob avg (s) | fastmob avg (s) | Speedup | Mem. reduction |
|---|---|---|---|---|
| `gravity_flows` | 89.621 | 9.174 | 9.8x | 0.0% |
| `radiation_flows` | 172.597 | 1.167 | 147.9x | 71.9% |
| `epr_10000a` | 444.050 | 4.075 | 109.0x | 96.9% |
| `density_epr_10000a` | 444.222 | 3.709 | 119.8x | n/a |
| `spatial_epr_10000a` | 440.084 | 4.035 | 109.1x | n/a |# Core i7-10700

**Methodology note**: this machine is shared with another user's unrelated, continuously-running CPU-bound jobs (see "Core i7 session" below for details) -- all numbers here were measured under that contention, not on an idle machine like the Xeon/Ryzen runs. Treat absolute times as inflated versus a clean run; relative fastmob-vs-skmob speedups are less affected since both libraries competed for the same contended CPU, but see the caveat below for why this isn't a perfectly clean wash.

## Preprocessing

### Brightkite (4M records) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 213.3837 | 0.6634 | 0.5024 | 321.7x | 424.7x | 99.9% | 23.6% |
| `compress` | 338.6663 | 0.3995 | 0.4699 | 847.6x | 720.7x | 100.0% | 55.3% |
| `stay_locations` | 427.4943 | 0.5111 | 0.4605 | 836.4x | 928.4x | 95.8% | 49.6% |
| `cluster` | 296.6725 | 4.5750 | 0.7039 | 64.8x | 421.5x | 47.8% | 34.9% |

### Brightkite (4M records) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 213.3837 | 0.4229 | 0.3693 | 504.5x | 577.9x | 100.0% | 37.5% |
| `compress` | 338.6663 | 0.5611 | 0.3460 | 603.6x | 978.7x | 100.0% | 56.3% |
| `stay_locations` | 427.4943 | 0.4330 | 0.4692 | 987.2x | 911.1x | 94.5% | 47.0% |
| `cluster` | 296.6725 | 4.4660 | 0.7024 | 66.4x | 422.3x | 47.8% | 31.7% |

### GeoLife (full) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 470.6498 | 3.6523 | 1.7719 | 128.9x | 265.6x | 100.0% | 0.0% |
| `compress` | 338.7317 | 2.0305 | 1.3267 | 166.8x | 255.3x | 100.0% | 0.0% |
| `stay_locations` | 359.4713 | 2.3142 | 1.6137 | 155.3x | 222.8x | 100.0% | 0.0% |
| `cluster` | error | 24.4756 | 3.1572 | n/a | n/a | n/a | n/a |

### GeoLife (full) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `filter` | 470.6498 | 3.1889 | 1.6531 | 147.6x | 284.7x | 100.0% | 0.0% |
| `compress` | 338.7317 | 1.9672 | 1.1350 | 172.2x | 298.4x | 100.0% | 0.0% |
| `stay_locations` | 359.4713 | 2.2199 | 1.8076 | 161.9x | 198.9x | 100.0% | 0.0% |
| `cluster` | error | 24.5932 | 3.2976 | n/a | n/a | n/a | n/a |

## Measures — Individual

### Brightkite (4M records, fair Indexed/Presorted) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 86.9169 | 0.5346 | 0.4890 | 162.6x | 177.7x | 100.0% | 83.1% |
| `home_location` | 153.8704 | 0.5993 | 0.4106 | 256.8x | 374.8x | 95.2% | 72.4% |
| `jump_lengths` | 85.0931 | 0.5128 | 0.4334 | 165.9x | 196.3x | 99.7% | 71.0% |
| `k_radius_of_gyration` | 269.4986 | 0.6637 | 0.3737 | 406.0x | 721.1x | 97.0% | 70.0% |
| `radius_of_gyration` | 63.4485 | 0.7389 | 0.5242 | 85.9x | 121.0x | 99.2% | 76.7% |
| `max_distance_from_home` | 344.3131 | 0.6610 | 0.5899 | 520.9x | 583.7x | 96.1% | 73.1% |
| `maximum_distance` | 85.4719 | 0.4611 | 0.5219 | 185.4x | 163.8x | 100.0% | 81.8% |
| `number_of_locations` | 59.1865 | 0.4427 | 0.5449 | 133.7x | 108.6x | 100.0% | 85.4% |
| `number_of_visits` | 19.4469 | 0.3722 | 0.4058 | 52.2x | 47.9x | 99.4% | 81.5% |
| `waiting_times` | 52.7200 | 0.5364 | 0.6485 | 98.3x | 81.3x | 86.6% | 61.5% |
| `random_entropy` | 58.5156 | 0.2105 | 0.2573 | 278.0x | 227.4x | 100.0% | 100.0% |
| `uncorrelated_entropy` | 74.6574 | 0.2066 | 0.2518 | 361.4x | 296.6x | 100.0% | 100.0% |
| `location_frequency` | 270.2561 | 0.5136 | 0.4014 | 526.2x | 673.3x | 99.4% | 80.8% |
| `frequency_rank` | 162.4460 | 0.4292 | 0.4604 | 378.5x | 352.8x | 100.0% | 78.6% |
| `recency_rank` | 128.4635 | 0.6188 | 0.4493 | 207.6x | 285.9x | 98.9% | 73.9% |
| `individual_mobility_network` | 103.5412 | 0.7389 | 0.5991 | 140.1x | 172.8x | 53.0% | 68.3% |

### Brightkite (4M records, fair Indexed/Presorted) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 80.8226 | 0.1316 | 0.1499 | 614.1x | 539.0x | 100.0% | 99.9% |
| `home_location` | 153.8874 | 0.2249 | 0.1039 | 684.2x | 1481.3x | 100.0% | 100.0% |
| `jump_lengths` | 79.1749 | 0.1874 | 0.1349 | 422.5x | 586.8x | 100.0% | 100.0% |
| `k_radius_of_gyration` | 270.3866 | 0.1956 | 0.1836 | 1382.4x | 1472.4x | 95.2% | 100.0% |
| `radius_of_gyration` | 63.4354 | 0.1004 | 0.0875 | 632.1x | 724.7x | 100.0% | 100.0% |
| `max_distance_from_home` | 338.2724 | 0.3684 | 0.2049 | 918.3x | 1650.8x | 100.0% | 100.0% |
| `maximum_distance` | 80.1019 | 0.1119 | 0.1190 | 715.9x | 673.0x | 100.0% | 100.0% |
| `number_of_locations` | 57.7531 | 0.1421 | 0.0842 | 406.4x | 686.2x | 100.0% | 100.0% |
| `number_of_visits` | 18.8697 | 0.0973 | 0.0703 | 193.9x | 268.4x | 100.0% | 99.9% |
| `waiting_times` | 48.4853 | 0.1900 | 0.1855 | 255.2x | 261.3x | 100.0% | 96.4% |
| `random_entropy` | 57.5114 | 0.1708 | 0.2043 | 336.7x | 281.5x | 100.0% | 99.9% |
| `uncorrelated_entropy` | 71.6591 | 0.1715 | 0.1717 | 417.9x | 417.3x | 99.9% | 100.0% |
| `location_frequency` | 270.8730 | 0.1019 | 0.2063 | 2658.3x | 1312.8x | 100.0% | 100.0% |
| `frequency_rank` | 162.3577 | 0.1800 | 0.1462 | 902.2x | 1110.5x | 100.0% | 100.0% |
| `recency_rank` | 126.4531 | 0.1859 | 0.2222 | 680.2x | 569.2x | 100.0% | 100.0% |
| `individual_mobility_network` | 98.3953 | 0.4819 | 0.1345 | 204.2x | 731.7x | 67.8% | 83.7% |

### GeoLife (full, data-invariant order) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 129.8323 | 0.6926 | 0.4625 | 187.5x | 280.7x | 100.0% | 0.0% |
| `home_location` | 14.1681 | 1.4146 | 0.5491 | 10.0x | 25.8x | 100.0% | 0.0% |
| `jump_lengths` | 128.0754 | 0.6188 | 0.3183 | 207.0x | 402.4x | 100.0% | 0.0% |
| `k_radius_of_gyration` | 33.8369 | 2.9134 | 2.5975 | 11.6x | 13.0x | 99.9% | 0.0% |
| `radius_of_gyration` | 123.5952 | 0.6228 | 0.4271 | 198.5x | 289.4x | 99.9% | 0.0% |
| `max_distance_from_home` | 112.7366 | 1.6625 | 0.7851 | 67.8x | 143.6x | 100.0% | 0.0% |
| `maximum_distance` | 130.9930 | 0.6270 | 0.4050 | 208.9x | 323.5x | 99.9% | 0.0% |
| `number_of_locations` | 393.2243 | 0.6619 | 0.5325 | 594.1x | 738.5x | 100.0% | 54.6% |
| `number_of_visits` | 4.8571 | 0.3174 | 0.2346 | 15.3x | 20.7x | 99.9% | 0.0% |
| `waiting_times` | 9.6248 | 0.5749 | 0.4395 | 16.7x | 21.9x | 100.0% | 0.0% |
| `random_entropy` | 381.5909 | 1.1764 | 1.0251 | 324.4x | 372.3x | 100.0% | 41.9% |
| `uncorrelated_entropy` | 397.3395 | 1.1558 | 1.0504 | 343.8x | 378.3x | 100.0% | 28.5% |
| `location_frequency` | 34.6654 | 2.6085 | 2.1825 | 13.3x | 15.9x | 100.0% | 0.0% |
| `frequency_rank` | 22.7050 | 2.3958 | 1.9160 | 9.5x | 11.9x | 100.0% | 0.0% |
| `recency_rank` | 20.1777 | 2.0335 | 1.4497 | 9.9x | 13.9x | 100.0% | 0.0% |
| `individual_mobility_network` | 240.4078 | 4.2318 | 2.1398 | 56.8x | 112.3x | 22.6% | 0.0% |

### GeoLife (full, data-invariant order) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `distance_straight_line` | 129.8323 | 0.6398 | 0.4442 | 202.9x | 292.3x | 70.9% | 0.0% |
| `home_location` | 14.1681 | 1.3377 | 0.5849 | 10.6x | 24.2x | 69.5% | 0.0% |
| `jump_lengths` | 128.0754 | 0.6285 | 0.4102 | 203.8x | 312.2x | 100.0% | 0.0% |
| `k_radius_of_gyration` | 33.8369 | 2.6610 | 2.6114 | 12.7x | 13.0x | 99.9% | 0.0% |
| `radius_of_gyration` | 123.5952 | 0.6044 | 0.3374 | 204.5x | 366.3x | 100.0% | 0.0% |
| `max_distance_from_home` | 112.7366 | 1.6772 | 0.7451 | 67.2x | 151.3x | 73.5% | 0.0% |
| `maximum_distance` | 130.9930 | 0.5477 | 0.4462 | 239.2x | 293.6x | 100.0% | 0.0% |
| `number_of_locations` | 393.2243 | 0.7732 | 0.6249 | 508.6x | 629.3x | 100.0% | 53.1% |
| `number_of_visits` | 4.8571 | 0.4212 | 0.1942 | 11.5x | 25.0x | 99.8% | 0.0% |
| `waiting_times` | 9.6248 | 0.5381 | 0.4340 | 17.9x | 22.2x | 100.0% | 0.0% |
| `random_entropy` | 381.5909 | 0.9782 | 0.9632 | 390.1x | 396.2x | 100.0% | 42.3% |
| `uncorrelated_entropy` | 397.3395 | 1.3421 | 1.0795 | 296.1x | 368.1x | 100.0% | 30.0% |
| `location_frequency` | 34.6654 | 2.5987 | 2.3903 | 13.3x | 14.5x | 89.6% | 0.0% |
| `frequency_rank` | 22.7050 | 2.4293 | 1.8648 | 9.3x | 12.2x | 100.0% | 0.0% |
| `recency_rank` | 20.1777 | 1.8896 | 1.4100 | 10.7x | 14.3x | 100.0% | 0.0% |
| `individual_mobility_network` | 240.4078 | 4.4987 | 2.2101 | 53.4x | 108.8x | 11.6% | 0.0% |

## Measures — Collective

### Brightkite (4M records) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 63.0628 | 0.2751 | 0.3116 | 229.3x | 202.4x | 100.0% | 100.0% |
| `visits_per_location` | 1.7333 | 2.7313 | 0.1901 | 0.6x | 9.1x | 100.0% | 69.6% |
| `homes_per_location` | 155.2554 | 0.2109 | 0.1420 | 736.0x | 1093.6x | 100.0% | 100.0% |
| `visits_per_time_unit` | 2.5933 | 0.9136 | 0.1511 | 2.8x | 17.2x | 97.2% | 100.0% |
| `random_location_entropy` | 677.8490 | 1.8308 | 0.3484 | 370.3x | 1945.7x | 100.0% | 62.5% |
| `uncorrelated_location_entropy` | timeout | 2.3476 | 0.7825 | n/a | n/a | n/a | n/a |

*skmob timed out on: `uncorrelated_location_entropy` (excluded from `paper_table.tex`'s n for this row -- n=5, not 6, Core i7-only).*

### Brightkite (4M records) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 60.2929 | 0.3820 | 0.3131 | 157.8x | 192.6x | 100.0% | 100.0% |
| `visits_per_location` | 1.1784 | 1.2826 | 0.2067 | 0.9x | 5.7x | 99.9% | 74.1% |
| `homes_per_location` | 156.2062 | 0.3091 | 0.2295 | 505.4x | 680.6x | 100.0% | 100.0% |
| `visits_per_time_unit` | 1.4464 | 0.5569 | 0.1036 | 2.6x | 14.0x | 100.0% | 99.8% |
| `random_location_entropy` | 683.8201 | 1.4525 | 0.4153 | 470.8x | 1646.6x | 100.0% | 65.7% |
| `uncorrelated_location_entropy` | timeout | 2.1308 | 0.8931 | n/a | n/a | n/a | n/a |

*skmob timed out on: `uncorrelated_location_entropy` (excluded from `paper_table.tex`'s n for this row -- n=5, not 6, Core i7-only).*

### GeoLife (full) — Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 4.1461 | 1.3701 | 1.0816 | 3.0x | 3.8x | 100.0% | 97.3% |
| `visits_per_location` | 27.8415 | 7.1521 | 0.5575 | 3.9x | 49.9x | 100.0% | 100.0% |
| `homes_per_location` | 13.8749 | 1.4987 | 0.9123 | 9.3x | 15.2x | 99.7% | 100.0% |
| `visits_per_time_unit` | 3.8731 | 3.4684 | 0.5438 | 1.1x | 7.1x | n/a | n/a |
| `random_location_entropy` | ~18880.2 (estimated) | 50.0309 | 5.5532 | 377.4x | 3399.9x | n/a | n/a |
| `uncorrelated_location_entropy` | ~28565.9 (estimated) | 75.9989 | 16.0552 | 375.9x | 1779.2x | n/a | n/a |

skmob's real full-scale run timed out at 900s/10800s originally; both
entropy ops' skmob times above are **estimated**, not measured -- a
power-law extrapolation from a 100k/500k/1M-row GeoLife calibration
curve on this machine (see `paper_table_notes.md`'s "Core i7 GeoLife
entropy timeout fix" section). Real single-iteration full-scale
measurements were later attempted for both ops with a 10h ceiling each;
both timed out without completing (`random_location_entropy` at
36107.4s wall, `uncorrelated_location_entropy` at 36105.5s wall --
neither is a valid timing, both checkpoints carry `status: timeout`).
The calibration-derived estimates above are therefore the final numbers
for this table, not a placeholder. Included in `paper_table.tex`'s n=6
for this row on that basis (marked with a $^{\dagger\dagger\dagger}$
footnote there).

### GeoLife (full) — Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `mean_square_displacement` | 4.1461 | 1.4680 | 1.0060 | 2.8x | 4.1x | 74.6% | 100.0% |
| `visits_per_location` | 27.8415 | 7.2964 | 0.6375 | 3.8x | 43.7x | 100.0% | 99.5% |
| `homes_per_location` | 13.8749 | 1.3204 | 0.8794 | 10.5x | 15.8x | 99.7% | 96.2% |
| `visits_per_time_unit` | 3.8731 | 3.3705 | 0.5265 | 1.1x | 7.4x | n/a | n/a |
| `random_location_entropy` | ~18880.2 (estimated) | 50.1785 | 5.5723 | 376.2x | 3387.5x | n/a | n/a |
| `uncorrelated_location_entropy` | ~28565.9 (estimated) | 76.8197 | 15.9606 | 371.9x | 1789.7x | n/a | n/a |

Same estimated-not-measured caveat as the Indexed table above -- GeoLife
measures use the data-invariant order methodology (same on-disk file
either way), so these are the same calibration-derived skmob estimates,
just re-divided by this order's own fastmob times.

## Generative Models (10k locations/agents)

No pandas/polars split -- this suite has a single fastmob code path per metric.

| Function | skmob avg (s) | fastmob avg (s) | Speedup | Mem. reduction |
|---|---|---|---|---|
| `gravity_flows` | 274.714 | 26.709 | 10.3x | 3.9% |
| `radiation_flows` | 585.824 | 4.086 | 143.4x | 71.9% |
| `epr_10000a` | 2130.996 | 22.346 | 95.4x | 97.0% |
| `density_epr_10000a` | 2113.191 | 22.471 | 94.0x | 97.0% |
| `spatial_epr_10000a` | 2117.242 | 24.260 | 87.3x | 97.0% |

## Privacy (Toy, 690 rows)

### Indexed

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `location_kl2` | 1714.0091 | 0.0321 | 0.0244 | 53390.2x | 70263.2x | 0.0% | 0.0% |
| `location_sequence_kl2` | 307.4111 | 0.0331 | 0.0136 | 9276.9x | 22669.4x | 19.9% | 19.9% |
| `location_time_kl2` | 1751.8424 | 0.0244 | 0.0340 | 71919.3x | 51598.1x | 28.4% | 28.4% |
| `unique_location_kl2` | 471.6781 | 0.0295 | 0.0288 | 15967.5x | 16371.2x | 19.1% | 19.1% |
| `location_frequency_kl2` | 585.1720 | 0.0248 | 0.0336 | 23576.5x | 17429.2x | 19.3% | 19.3% |
| `location_probability_kl2` | 454.3640 | 0.0178 | 0.0319 | 25507.2x | 14223.8x | 12.8% | 12.8% |
| `location_proportion_kl2` | 668.9090 | 0.0385 | 0.0232 | 17380.0x | 28813.1x | 19.1% | 19.1% |
| `home_work` | 126.9461 | 0.0225 | 0.0178 | 5646.8x | 7112.4x | 20.7% | 20.7% |

### Presorted

| Function | skmob avg (s) | fastmob pandas avg (s) | fastmob polars avg (s) | Speedup pandas | Speedup polars | Mem. reduction pandas | Mem. reduction polars |
|---|---|---|---|---|---|---|---|
| `location_kl2` | 1717.4257 | 0.0227 | 0.0344 | 75691.8x | 49944.4x | 0.0% | 0.0% |
| `location_sequence_kl2` | 308.3955 | 0.0188 | 0.0224 | 16376.8x | 13794.8x | 19.9% | 19.9% |
| `location_time_kl2` | 1756.8297 | 0.0373 | 0.0313 | 47080.0x | 56088.2x | 28.4% | 28.4% |
| `unique_location_kl2` | 455.8010 | 0.0416 | 0.0253 | 10945.4x | 17993.6x | 19.1% | 19.1% |
| `location_frequency_kl2` | 582.6507 | 0.0274 | 0.0185 | 21241.4x | 31497.2x | 19.3% | 19.3% |
| `location_probability_kl2` | 453.0276 | 0.0125 | 0.0249 | 36154.1x | 18188.2x | 12.8% | 12.8% |
| `location_proportion_kl2` | 668.1929 | 0.0334 | 0.0342 | 20010.7x | 19533.5x | 19.1% | 19.1% |
| `home_work` | 127.1884 | 0.0175 | 0.0336 | 7280.1x | 3783.6x | 20.7% | 20.7% |

Memory reduction mirrors the Xeon/Ryzen methodology above: skmob's Memray peak-heap vs. the *better* of fastmob pandas/polars, same value shown in both memory columns. `location_kl2` shows 0% (clamped) on both orders because fastmob's own peak heap for that attack was anomalously large (~205MB pandas, ~205-209MB polars, vs. skmob's ~0.4MB) -- this reproduces the same one-off `location_kl2` spike already flagged as unexplained in the 2026-08-20 methodology notes above (there it hit polars only, on the Xeon run; here it hit both backends on Indexed and polars only on Presorted). Still not chased down -- flagged again for whoever next investigates privacy memory numbers.
