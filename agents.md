# Benchmark plot conventions

## Measures runtime figures

Measures runtime plots use two independent visual encodings:

- Dot color identifies the library/backend. `fastmob pandas` and `fastmob polars` are separate library entries and must have distinct colors; comparison libraries each receive their own color from the comprehensive measures palette. Colors must not be reused while a palette entry remains available.
- Dot marker identifies CPU architecture. The repository defaults are `Xeon` (circle), `Ryzen` (triangle), and `Core i7` (square). Unknown architectures use a fallback marker.

The figure must contain separate `Library` and `CPU` legends explaining these encodings. CPU names should use the compact default labels above rather than full model strings.
