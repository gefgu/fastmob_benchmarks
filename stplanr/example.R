# Minimal smoke test for stplanr: convert origin-destination (OD) data into
# spatial desire lines using the package's bundled sample datasets.
library(stplanr)

od_data <- stplanr::flow[1:5, ]
print(od_data)

l <- od2line(flow = od_data, zones = cents_sf)
print(l)

cat("\nTotal desire-line length (m):\n")
print(sum(sf::st_length(l)))
