# Benchmark plot conventions

## Measures runtime figures

Measures runtime plots use two independent visual encodings:

- Dot color identifies the library/backend. `fastmob pandas` and `fastmob polars` are separate library entries and must have distinct colors; comparison libraries each receive their own color from the comprehensive measures palette. Colors must not be reused while a palette entry remains available.
- Dot marker identifies the combined CPU architecture and input order. The six repository defaults are `Ryzen / Indexed` (up triangle), `Ryzen / Presorted` (down triangle), `Core i7 / Indexed` (square), `Core i7 / Presorted` (diamond), `Xeon / Indexed` (circle), and `Xeon / Presorted` (filled-plus). Unknown combinations use a fallback marker.

The figure must contain separate `Library` and `CPU + input order` legends explaining these encodings. CPU names should use the compact default labels above rather than full model strings.

The canonical combined runtime figure is a 3-column by 2-row layout: the
individual semantic groups occupy the top row and all collective measures are
combined in a single panel spanning the bottom row. Alternate metric rows use
a light gray background band, matching the table-style row striping.

Each metric row receives vertical space proportional to the number of dots it
contains. Dots within a row are centered around that row's position, so sparse
comparisons remain compact while dense comparisons have enough room for their
markers and error bars. The same format is used for the memory figure.
