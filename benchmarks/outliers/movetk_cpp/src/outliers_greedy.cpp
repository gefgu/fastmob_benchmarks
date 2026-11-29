// outlier-detection oracle driver: Greedy, for MoveTK.
//
// Hand-rolled CSV parse (uid,row_index,lat,lon,timestamp_s -- raw WGS84
// coordinates and Unix epoch seconds, no projection needed) of a small
// Brightkite slice, one
// movetk::outlierdetection::OutlierDetection<..., greedy_outlier_detector_tag>
// run per user using the real geographic linear-speed-bounded predicate
// (movetk::geo::distance_exact / time delta, in metres/second), and a
// minimal hand-rolled JSON writer of the resulting kept row indices.
//
// The predicate needs a probe-point type exposing LAT/LON/SAMPLE_DATE
// columns (see OutlierDetectionPredicates.h's geo_coordinates_tag
// specialization); rather than pulling in the full CartesianProbeTraits
// CSV-reader infra used by the simplification examples (which is oriented
// around already-projected coordinates), this driver defines a minimal
// local probe-traits type over a plain tuple<double, double, size_t>.
#include <algorithm>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <tuple>
#include <vector>

#include "movetk/geo/geo.h"
#include "movetk/metric/Norm.h"
#include "movetk/outlierdetection/GreedyOutlierDetector.h"
#include "movetk/outlierdetection/OutlierDetectionPredicates.h"
#include "movetk/utils/GeometryBackendTraits.h"

#include "bench_protocol.hpp"

using MovetkGeometryKernel = typename GeometryKernel::MovetkGeometryKernel;
using Norm = GeometryKernel::Norm;

namespace geo_probe {
enum ProbeColumns { LAT, LON, SAMPLE_DATE };
using ProbePoint = std::tuple<MovetkGeometryKernel::NT, MovetkGeometryKernel::NT, std::size_t>;
struct ProbeTraits {
	using ProbeColumns = geo_probe::ProbeColumns;
};
}  // namespace geo_probe

using OutlierDetectionTraits =
    movetk::outlierdetection::OutlierDetectionTraits<geo_probe::ProbeTraits, MovetkGeometryKernel, Norm>;
using Test = movetk::outlierdetection::
    TEST<movetk::outlierdetection::linear_speed_bounded_test_tag, movetk::algo::geo_coordinates_tag, OutlierDetectionTraits>;
using OutlierDetector = movetk::outlierdetection::
    OutlierDetection<OutlierDetectionTraits, Test, movetk::outlierdetection::greedy_outlier_detector_tag>;

struct Row {
	std::string uid;
	long row_index;
	double lat;
	double lon;
	std::size_t timestamp_s;
};

static std::vector<Row> read_csv(const std::string &path) {
	std::ifstream file(path);
	if (!file) {
		std::cerr << "failed to open " << path << "\n";
		std::exit(1);
	}
	std::vector<Row> rows;
	std::string line;
	std::getline(file, line);  // header: uid,row_index,lat,lon,timestamp_s
	while (std::getline(file, line)) {
		std::stringstream ss(line);
		std::string uid, row_index_s, lat_s, lon_s, ts_s;
		std::getline(ss, uid, ',');
		std::getline(ss, row_index_s, ',');
		std::getline(ss, lat_s, ',');
		std::getline(ss, lon_s, ',');
		std::getline(ss, ts_s, ',');
		rows.push_back({uid, std::stol(row_index_s), std::stod(lat_s), std::stod(lon_s),
		                static_cast<std::size_t>(std::stoul(ts_s))});
	}
	return rows;
}

int main(int argc, char **argv) {
	if (argc < 3) {
		std::cerr << "usage: " << argv[0] << " <csv path> <max_speed_kmh> [output json path]\n";
		return 1;
	}
	std::string csv_path = argv[1];
	double max_speed_kmh = std::stod(argv[2]);
	std::string out_path = argc >= 4 ? argv[3] : "";
	// The geo predicate's threshold is metres/second; fastmob's kernels take
	// km/h, so convert once here to keep the CLI argument apples-to-apples
	// with fastmob's own `max_speed_kmh` parameter.
	auto threshold = static_cast<Test::NT>(max_speed_kmh / 3.6);

	auto rows = read_csv(csv_path);
	auto bench_probe = bench::begin();

	std::map<std::string, std::vector<Row>> by_user;
	for (auto &row : rows) {
		by_user[row.uid].push_back(row);
	}

	std::ostringstream json;
	json << "{\n";
	bool first_user = true;
	for (auto &entry : by_user) {
		const std::string &uid = entry.first;
		auto &user_rows = entry.second;
		std::vector<geo_probe::ProbePoint> trajectory;
		trajectory.reserve(user_rows.size());
		for (auto &row : user_rows) {
			trajectory.emplace_back(row.lat, row.lon, row.timestamp_s);
		}

		std::vector<std::size_t> kept;
		if (trajectory.size() <= 1) {
			for (std::size_t i = 0; i < trajectory.size(); ++i) {
				kept.push_back(i);
			}
		} else {
			std::vector<std::vector<geo_probe::ProbePoint>::const_iterator> result;
			OutlierDetector outlier_detector(threshold);
			outlier_detector(std::cbegin(trajectory), std::cend(trajectory), std::back_inserter(result));
			for (auto &it : result) {
				kept.push_back(static_cast<std::size_t>(std::distance(trajectory.cbegin(), it)));
			}
		}

		if (!first_user) {
			json << ",\n";
		}
		first_user = false;
		json << "  \"" << uid << "\": [";
		for (std::size_t i = 0; i < kept.size(); ++i) {
			if (i > 0) {
				json << ", ";
			}
			json << user_rows[kept[i]].row_index;
		}
		json << "]";
	}
	json << "\n}\n";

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
