// jump_lengths benchmark: read + compute, for MoveTK.
//
// Hand-rolled CSV parse (same as jump_lengths_baseline.cpp) + movetk::geo::distance_exact
// (GeographicLib geodesic distance, matches what MoveTK's own examples --
// compute_statistics.cpp, geolife_distance_heading.cpp -- use for real
// lat/lon data) for consecutive same-user rows. The input is presorted by
// (user, check-in_time), so consecutive same-user rows are already in the
// right order -- no grouping/sorting needed here.
//
// Deliberately NOT using MoveTK's ProbeReader/TrajectoryReader/ParseDate
// I/O framework: that machinery is hard-coded around Geolife's schema and
// date format, and retrofitting it for Brightkite's ISO-8601 timestamps
// would add complexity to the I/O path without touching the thing this
// benchmark actually measures -- distance_exact's geodesic computation.
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "bench_protocol.hpp"
#include "movetk/geo/geo.h"

struct Row {
	std::string user;
	double latitude;
	double longitude;
};

int main(int argc, char **argv) {
	if (argc < 2) {
		std::cerr << "usage: " << argv[0] << " <csv path>\n";
		return 1;
	}

	std::ifstream file(argv[1]);
	if (!file) {
		std::cerr << "failed to open " << argv[1] << "\n";
		return 1;
	}

	std::vector<Row> rows;
	std::string line;
	std::getline(file, line);  // header

	while (std::getline(file, line)) {
		std::stringstream ss(line);
		std::string user, check_in_time, lat_s, lon_s, location_id;
		std::getline(ss, user, ',');
		std::getline(ss, check_in_time, ',');
		std::getline(ss, lat_s, ',');
		std::getline(ss, lon_s, ',');
		std::getline(ss, location_id, ',');
		rows.push_back({user, std::stod(lat_s), std::stod(lon_s)});
	}

	auto bench_probe = bench::begin();
	long n_distances = 0;
	for (size_t i = 1; i < rows.size(); ++i) {
		if (rows[i].user == rows[i - 1].user) {
			movetk::geo::distance_exact(rows[i - 1].latitude, rows[i - 1].longitude,
			                             rows[i].latitude, rows[i].longitude);
			++n_distances;
		}
	}

	bench::end(bench_probe);

	std::cout << n_distances << "\n";
	return 0;
}
