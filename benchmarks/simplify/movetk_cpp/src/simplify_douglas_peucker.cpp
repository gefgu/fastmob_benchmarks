// simplify oracle driver: Douglas-Peucker, for MoveTK.
//
// Same CSV format as simplify_imai_iri.cpp/simplify_chan_chin.cpp
// (uid,row_index,x_km,y_km -- already projected to local planar kilometre
// coordinates by the same equirectangular formula fastmob's own
// project_local_planar_km uses, per-user mean latitude, so this driver and
// fastmob compare apples-to-apples on identical coordinates and an
// identical epsilon_km threshold), but instantiates
// movetk::simplification::DouglasPeucker<MovetkGeometryKernel, FindFarthest>
// -- the same template MoveTK's own stock
// src-repo/examples/douglas_peucker_simplification.cpp demonstrates -- to
// match fastmob's simplify_douglas_peucker operation specifically (Imai-Iri/
// Chan-Chin are different algorithms fastmob doesn't implement).
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>

#include "movetk/Simplification.h"
#include "movetk/geom/GeometryInterface.h"
#include "movetk/metric/Norm.h"
#include "movetk/utils/GeometryBackendTraits.h"

#include "bench_protocol.hpp"

using MovetkGeometryKernel = typename GeometryKernel::MovetkGeometryKernel;
using Norm = GeometryKernel::Norm;
using FindFarthest = movetk::simplification::FindFarthest<MovetkGeometryKernel, Norm>;
using DouglasPeuckerAlgo = movetk::simplification::DouglasPeucker<MovetkGeometryKernel, FindFarthest>;

struct Row {
	std::string uid;
	long row_index;
	double x_km;
	double y_km;
};

static std::vector<Row> read_csv(const std::string &path) {
	std::ifstream file(path);
	if (!file) {
		std::cerr << "failed to open " << path << "\n";
		std::exit(1);
	}
	std::vector<Row> rows;
	std::string line;
	std::getline(file, line);  // header: uid,row_index,x_km,y_km
	while (std::getline(file, line)) {
		std::stringstream ss(line);
		std::string uid, row_index_s, x_s, y_s;
		std::getline(ss, uid, ',');
		std::getline(ss, row_index_s, ',');
		std::getline(ss, x_s, ',');
		std::getline(ss, y_s, ',');
		rows.push_back({uid, std::stol(row_index_s), std::stod(x_s), std::stod(y_s)});
	}
	return rows;
}

int main(int argc, char **argv) {
	if (argc < 3) {
		std::cerr << "usage: " << argv[0] << " <csv path> <epsilon_km> [output json path]\n";
		return 1;
	}
	std::string csv_path = argv[1];
	double epsilon_km = std::stod(argv[2]);
	std::string out_path = argc >= 4 ? argv[3] : "";

	auto rows = read_csv(csv_path);
	auto bench_probe = bench::begin();

	std::map<std::string, std::vector<Row>> by_user;
	for (auto &row : rows) {
		by_user[row.uid].push_back(row);
	}

	movetk::geom::MakePoint<MovetkGeometryKernel> make_point;

	std::ostringstream json;
	json << "{\n";
	bool first_user = true;
	for (auto &entry : by_user) {
		const std::string &uid = entry.first;
		auto &user_rows = entry.second;
		using PolyLine = std::vector<MovetkGeometryKernel::MovetkPoint>;
		PolyLine polyline;
		polyline.reserve(user_rows.size());
		for (auto &row : user_rows) {
			polyline.push_back(make_point({row.x_km, row.y_km}));
		}

		std::vector<long> kept;
		if (polyline.size() <= 2) {
			for (std::size_t i = 0; i < polyline.size(); ++i) {
				kept.push_back(static_cast<long>(i));
			}
		} else {
			std::vector<PolyLine::const_iterator> result;
			DouglasPeuckerAlgo douglas_peucker(epsilon_km);
			douglas_peucker(std::begin(polyline), std::end(polyline), std::back_inserter(result));
			for (auto reference : result) {
				kept.push_back(static_cast<long>(std::distance(polyline.cbegin(), reference)));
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
			json << user_rows[static_cast<std::size_t>(kept[i])].row_index;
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
