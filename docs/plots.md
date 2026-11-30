# Plot conventions

Figures are produced from result directories by `benchmarks/plot_benchmarks.py` (shared helpers in
`benchmarks/plotting_common.py`):

```bash
bash scripts/reproduce.sh figures
python benchmarks/plot_benchmarks.py --suite measures --metric both
python benchmarks/plot_benchmarks.py --suite privacy --results-root benchmarks/privacy/results/<host label>
python benchmarks/plot_benchmarks.py --help
```

Without `--output-dir`, figures are written to `benchmarks/<suite>/results/`. Rows whose host cannot be determined are
dropped unless `--include-unknown-host` is passed (exploration only, never for paper figures). Error bars show the
spread of the timing iterations (METHODOLOGY.md, section 10).

## Measures runtime figures

Measures runtime plots use two independent visual encodings:

- **Dot colour identifies the library or backend.** `fastmob pandas` and `fastmob polars` are separate entries with
  distinct colours; each comparison library receives its own colour from the comprehensive measures palette. A colour
  is not reused while a palette entry remains available.
- **Dot marker identifies the CPU architecture combined with the input order.** The six defaults are:

  | CPU + input order | Marker |
  |---|---|
  | `Ryzen / Indexed` | up triangle |
  | `Ryzen / Presorted` | down triangle |
  | `Core i7 / Indexed` | square |
  | `Core i7 / Presorted` | diamond |
  | `Xeon / Indexed` | circle |
  | `Xeon / Presorted` | filled plus |

  Unknown combinations use a fallback marker.

The figure carries two legends side by side, `Library` and `CPU + input order`. CPU names use the compact labels
above, not full model strings.

## Layout

- The canonical combined runtime figure is 3 columns by 2 rows: the individual semantic groups fill the top row and
  all collective measures share one panel spanning the bottom row.
- Alternate metric rows have a light grey background band, like table row striping.
- Each metric row receives vertical space proportional to the number of dots it contains, and the dots are centred
  on the row, so dense comparisons have room for markers and error bars while sparse rows stay compact.
- The memory figure uses the same dot-plot format.
- Memory values below 0.1 MB are drawn at 0.1 MB (log axes cannot show 0); they are never dropped.
