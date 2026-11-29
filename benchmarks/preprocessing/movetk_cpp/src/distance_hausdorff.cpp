// distance oracle driver: symmetric discrete Hausdorff distance, for
// MoveTK.
//
// Same metric-choice reasoning as distance_frechet.cpp (see that file's
// header comment and this suite's results_notes.md): MoveTK's own
// `movetk::metric::Discrete_Hausdorff<Kernel, Norm>`
// (movetk/src-repo/src/include/movetk/metric/distances/DiscreteHausdorff.h)
// only sees vector differences between already-projected points, so it
// cannot compute a true geographic distance. This driver reimplements the
// same O(n*m) singlesided/symmetric structure MoveTK's own header uses
// (for each point in `from`, the minimum distance to any point in `to`,
// then the max over `from`; symmetric = max(directed(a,b), directed(b,a)))
// directly against a hand-rolled `haversine_km` matching fastmob's exact
// formula/radius (see fastmob-core/src/trajectory/distance.rs's
// `hausdorff_distance_impl`/`directed_hausdorff_km`), so the resulting
// value measures the identical metric fastmob measures.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <limits>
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

// Matches fastmob-core/src/utils/haversine.rs's haversine_km exactly.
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

// Directed Hausdorff (km): for each point in `from`, the distance to its
// nearest neighbor in `to`, then the max over `from`. Same brute-force
// O(n*m) structure as fastmob's directed_hausdorff_km and MoveTK's own
// singlesided_discrete_hausdorff.
static double directed_hausdorff_km(const std::vector<Point> &from, const std::vector<Point> &to) {
	double max_dist = 0.0;
	for (const auto &p : from) {
		double min_dist = std::numeric_limits<double>::infinity();
		for (const auto &q : to) {
			double d = haversine_km(p.lat, p.lon, q.lat, q.lon);
			min_dist = std::min(min_dist, d);
		}
		max_dist = std::max(max_dist, min_dist);
	}
	return max_dist;
}

static double hausdorff_km(const std::vector<Point> &a, const std::vector<Point> &b) {
	double a_to_b = directed_hausdorff_km(a, b);
	double b_to_a = directed_hausdorff_km(b, a);
	return std::max(a_to_b, b_to_a);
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

	double distance_km = hausdorff_km(traj_a, traj_b);

	std::ostringstream json;
	json << "{\n"
	     << "  \"distance_km\": " << distance_km << ",\n"
	     << "  \"metric\": \"symmetric_discrete_hausdorff_haversine_km\",\n"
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
