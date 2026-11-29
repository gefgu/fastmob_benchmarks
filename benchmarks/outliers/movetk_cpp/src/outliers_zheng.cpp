// outlier-detection oracle driver: Zheng, for MoveTK.
//
// Same CSV format and geo probe-traits setup as outliers_greedy.cpp; see
// that file's header comment for the rationale.
//
// Note: MoveTK's real ZhengOutlierDetector.h has an apparent bug -- its
// forward-scan loop declares `prev` once before the loop and never
// reassigns it, so every predicate call compares the *first* element of the
// whole range against the current element, not the immediately preceding
// one (contradicting the class's own doc comment, which describes an
// adjacent-pair test). This driver runs the real, unmodified MoveTK class
// as-is (bugs included) so the resulting JSON reflects what actually ships
// in MoveTK today; fastmob's own zheng.rs deliberately follows the
// documented adjacent-pair intent instead (see that file's doc comment),
// so a real divergence between fastmob and this cache is expected and
// documented at the fastmob-side parity test, not a bug in this driver.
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
#include "movetk/outlierdetection/OutlierDetection.h"
#include "movetk/outlierdetection/OutlierDetectionPredicates.h"
#include "movetk/outlierdetection/ZhengOutlierDetector.h"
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
    OutlierDetection<OutlierDetectionTraits, Test, movetk::outlierdetection::zheng_outlier_detector_tag>;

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
	if (argc < 4) {
		std::cerr << "usage: " << argv[0] << " <csv path> <max_speed_kmh> <min_seg_size> [output json path]\n";
		return 1;
	}
	std::string csv_path = argv[1];
	double max_speed_kmh = std::stod(argv[2]);
	std::size_t min_seg_size = static_cast<std::size_t>(std::stoul(argv[3]));
	std::string out_path = argc >= 5 ? argv[4] : "";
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
			OutlierDetector outlier_detector(threshold, min_seg_size);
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
