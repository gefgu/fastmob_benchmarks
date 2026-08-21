# od_matrix benchmark: baseline (load + build flow/zones, no od2line call), for stplanr.
suppressMessages({
  library(data.table)
  library(sf)
})

args <- commandArgs(trailingOnly = TRUE)
data_path <- args[1]

df <- fread(data_path, showProgress = FALSE)
setnames(df, c("user", "check-in_time", "latitude", "longitude", "location_id"),
          c("user", "ts", "lat", "lon", "location_id"))
setorder(df, user, ts)

df[, dest := shift(location_id, -1), by = user]
df[, dest_lat := shift(lat, -1), by = user]
df[, dest_lon := shift(lon, -1), by = user]
od <- df[!is.na(dest) & location_id != dest]

flow <- od[, .(count = .N), by = .(location_id, dest)]
setnames(flow, c("location_id", "dest"), c("origin", "destination"))

zones_dt <- unique(df[, .(location_id, lat, lon)], by = "location_id")
zones <- st_as_sf(zones_dt, coords = c("lon", "lat"), crs = 4326)

cat(nrow(flow), "\n")
