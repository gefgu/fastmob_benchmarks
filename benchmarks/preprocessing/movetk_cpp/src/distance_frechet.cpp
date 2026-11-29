// distance oracle driver: discrete Fréchet distance, for MoveTK.
//
// Metric-choice note (see this suite's results_notes.md "Unit/coordinate
// system" section for the full reasoning): MoveTK's own
// `movetk::metric::Discrete_Frechet<Kernel, Norm>`
// (movetk/src-repo/src/include/movetk/metric/distances/DiscreteFrechet.h)
// only ever sees the *difference vector* between two already-projected
// `MovetkPoint`s (`norm(*iter_b - *iter_a)`) -- it never has access to the
// two points' absolute coordinates, so a real geographic distance (which
// needs absolute latitude, not just a delta, e.g. haversine's cos(lat)
// terms) cannot be plugged in as a `Norm` template parameter without
// hacking the header. Rather than settle for Euclidean-on-projected-meters
// (a *different*, approximate metric) or pull in `movetk::geo::distance_exact`
// (WGS84-ellipsoid geodesic via GeographicLib -- accurate, but still a
// *different* formula/radius than fastmob's spherical haversine, so a
// number computed with it wouldn't be measuring the same thing fastmob
// measures), this driver reimplements the classic O(n*m) discrete Fréchet
// DP recurrence directly (identical recurrence to both MoveTK's own header
// and fastmob's `frechet_distance_impl` in fastmob-core/src/trajectory/
// distance.rs) against a hand-rolled `haversine_km` matching fastmob's
// exact formula and Earth radius (6371.0088 km, `geo` crate's Haversine
// radius -- see fastmob-core/src/utils/haversine.rs). This makes the
// resulting distance value bit-for-bit-comparable (modulo floating-point
// evaluation order) with fastmob's own frechet_distance_impl output, which
// is the whole point of this benchmark: timing the *same* computation, not
// a different approximation of it.
//
// Trajectories are the fixed single-user pair from prepare_data.py (same
// selection as run_table_benchmarks.py's load_distance_pair): plain
// lat,lon CSVs, no uid/timestamp columns needed since each file is already
// exactly one user's trajectory.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "bench_protocol.hpp"

struct Point {
	double lat;
	double lon;
};

static std::vector<Point> read_csv(const std::string &path) {
	std::ifstream file(path);
	if (!file) {
		std::cerr << "failed to open " << path << "\n";
		std::exit(1);
	}
	std::vector<Point> points;
	std::string line;
	std::getline(file, line);  // header: lat,lon
	while (std::getline(file, line)) {
		std::stringstream ss(line);
		std::string lat_s, lon_s;
		std::getline(ss, lat_s, ',');
		std::getline(ss, lon_s, ',');
		points.push_back({std::stod(lat_s), std::stod(lon_s)});
	}
	return points;
}

// Matches fastmob-core/src/utils/haversine.rs's haversine_km exactly: same
// mean-Earth-radius constant (6371.0088 km, the `geo` crate's Haversine
// radius) and the same standard haversine formula.
static constexpr double EARTH_RADIUS_KM = 6371.0088;

static double haversine_km(double lat1, double lon1, double lat2, double lon2) {
	double phi1 = lat1 * M_PI / 180.0;
	double phi2 = lat2 * M_PI / 180.0;
	double dphi = (lat2 - lat1) * M_PI / 180.0;
	double dlambda = (lon2 - lon1) * M_PI / 180.0;
	double a = std::sin(dphi / 2.0) * std::sin(dphi / 2.0) +
	           std::cos(phi1) * std::cos(phi2) * std::sin(dlambda / 2.0) * std::sin(dlambda / 2.0);
	double c = 2.0 * std::atan2(std::sqrt(a), std::sqrt(1.0 - a));
	return EARTH_RADIUS_KM * c;
}

// Classic discrete Fréchet distance, bottom-up DP over the full n*m matrix
// -- identical recurrence to fastmob's frechet_distance_impl (Eiter &
// Mannila 1994's coupling-measure formulation): ca[i][j] is the Fréchet
// distance between the length-(i+1) prefix of a and length-(j+1) prefix of
// b. At n=m=3000 (this suite's fixed trajectory cap) the matrix is
// 3000*3000*8 bytes ~= 72MB, comfortably in memory, so no need for MoveTK's
// header's rolling-single-row memory optimization.
static double discrete_frechet_km(const std::vector<Point> &a, const std::vector<Point> &b) {
	std::size_t n = a.size();
	std::size_t m = b.size();
	std::vector<std::vector<double>> ca(n, std::vector<double>(m, 0.0));
	for (std::size_t i = 0; i < n; ++i) {
		for (std::size_t j = 0; j < m; ++j) {
			double d = haversine_km(a[i].lat, a[i].lon, b[j].lat, b[j].lon);
			if (i == 0 && j == 0) {
				ca[i][j] = d;
			} else if (i == 0) {
				ca[i][j] = std::max(ca[0][j - 1], d);
			} else if (j == 0) {
				ca[i][j] = std::max(ca[i - 1][0], d);
			} else {
				ca[i][j] = std::max(std::min({ca[i - 1][j], ca[i - 1][j - 1], ca[i][j - 1]}), d);
			}
		}
	}
	return ca[n - 1][m - 1];
}

int main(int argc, char **argv) {
	if (argc < 3) {
		std::cerr << "usage: " << argv[0] << " <trajectory_a.csv> <trajectory_b.csv> [output json path]\n";
		return 1;
	}
	std::string path_a = argv[1];
	std::string path_b = argv[2];
	std::string out_path = argc >= 4 ? argv[3] : "";

	auto traj_a = read_csv(path_a);
	auto traj_b = read_csv(path_b);
	auto bench_probe = bench::begin();

	double distance_km = discrete_frechet_km(traj_a, traj_b);

	std::ostringstream json;
	json << "{\n"
	     << "  \"distance_km\": " << distance_km << ",\n"
	     << "  \"metric\": \"discrete_frechet_haversine_km\",\n"
	     << "  \"n_a\": " << traj_a.size() << ",\n"
	     << "  \"n_b\": " << traj_b.size() << "\n"
	     << "}\n";

	bench::end(bench_probe);

	if (out_path.empty()) {
		std::cout << json.str();
	} else {
		std::ofstream out(out_path);
		out << json.str();
		std::cout << "wrote " << out_path << "\n";
	}
	return 0;
}
