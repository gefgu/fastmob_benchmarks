// distance benchmark: baseline (read-only), for MoveTK.
//
// Reads both single-user trajectory CSVs (lat,lon -- no uid/timestamp
// columns needed, since distance_frechet.cpp/distance_hausdorff.cpp compare
// exactly one fixed pair of trajectories, not a whole multi-user dataframe;
// see prepare_data.py) with the same hand-rolled parse those two drivers
// use, minus the distance computation itself -- isolates pure I/O + basic
// type parsing, matching outliers_baseline.cpp/simplify_baseline.cpp's role
// for their suites.
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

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

int main(int argc, char **argv) {
	if (argc < 3) {
		std::cerr << "usage: " << argv[0] << " <trajectory_a.csv> <trajectory_b.csv>\n";
		return 1;
	}
	auto traj_a = read_csv(argv[1]);
	auto traj_b = read_csv(argv[2]);
	std::cout << (traj_a.size() + traj_b.size()) << "\n";
	return 0;
}
