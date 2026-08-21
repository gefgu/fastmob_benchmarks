# stplanr/OSRM child: routes each OD pair via stplanr::route_osrm() against a
# locally running OSRM server (R -> HTTP -> OSRM C++ daemon -> HTTP -> R), a
# whole-stack comparison, not an isolated-algorithm one -- see
# ../network/placeholder.tex's footnote for why. Timing is measured here in R
# (Sys.time()); the parent Python orchestrator wraps this whole process with
# `/usr/bin/time -v` for whole-process peak RSS (no R-native profiler used).
#
# Usage:
#   Rscript compute_stplanr.R <operation> <osrm_server> <pairs_csv>
#   operation: distances | routes | od_lines
#   pairs_csv: columns from_lat,from_lng,to_lat,to_lng

suppressMessages(library(stplanr))
suppressMessages(library(sf))
suppressMessages(library(jsonlite))

args <- commandArgs(trailingOnly = TRUE)
operation <- args[1]
osrm_server <- args[2]
pairs_csv <- args[3]

pairs <- read.csv(pairs_csv)
n_pairs <- nrow(pairs)

route_one <- function(i) {
  tryCatch(
    route_osrm(
      c(pairs$from_lng[i], pairs$from_lat[i]),
      c(pairs$to_lng[i], pairs$to_lat[i]),
      osrm.server = osrm_server,
      osrm.profile = "driving"
    ),
    error = function(e) NULL
  )
}

start_time <- Sys.time()

if (operation == "distances") {
  total_distance <- 0
  n_connected <- 0
  for (i in seq_len(n_pairs)) {
    r <- route_one(i)
    if (!is.null(r)) {
      total_distance <- total_distance + r$distance[1]
      n_connected <- n_connected + 1
    }
  }
  extra <- list(n_pairs = n_pairs, n_connected = n_connected)
} else if (operation == "routes") {
  total_points <- 0
  n_connected <- 0
  for (i in seq_len(n_pairs)) {
    r <- route_one(i)
    if (!is.null(r)) {
      total_points <- total_points + nrow(st_coordinates(r))
      n_connected <- n_connected + 1
    }
  }
  extra <- list(n_pairs = n_pairs, n_connected = n_connected, n_route_points = total_points)
} else if (operation == "od_lines") {
  routes <- list()
  for (i in seq_len(n_pairs)) {
    r <- route_one(i)
    if (!is.null(r)) {
      r$flow <- 1
      routes[[length(routes) + 1]] <- r
    }
  }
  extra <- list(n_pairs = n_pairs, n_connected = length(routes))
  if (length(routes) > 0) {
    routes_sf <- do.call(rbind, routes)
    aggregated <- overline(routes_sf, attrib = "flow")
    extra$n_edges_touched <- nrow(aggregated)
  } else {
    extra$n_edges_touched <- 0
  }
} else {
  stop(paste("unknown operation:", operation))
}

elapsed <- as.numeric(difftime(Sys.time(), start_time, units = "secs"))

result <- c(list(status = "ok", elapsed_seconds = elapsed), extra)
cat(paste0("__FASTMOB_NETWORK_STPLANR_RESULT__=", toJSON(result, auto_unbox = TRUE)), "\n")
