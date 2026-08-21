# od_matrix benchmark: load + build flow/zones + od2line, for stplanr.
suppressMessages({
  library(data.table)
  library(sf)
  library(stplanr)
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
flow <- as.data.frame(flow)

zones_dt <- unique(df[, .(location_id, lat, lon)], by = "location_id")
zones <- st_as_sf(zones_dt, coords = c("lon", "lat"), crs = 4326)

l <- od2line(flow = flow, zones = zones, silent = TRUE)

cat(nrow(l), "\n")
