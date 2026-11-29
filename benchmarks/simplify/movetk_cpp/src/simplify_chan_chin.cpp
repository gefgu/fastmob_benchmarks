// simplify oracle driver: Chan-Chin, for MoveTK.
//
// Hand-rolled CSV parse (uid,row_index,x_km,y_km -- already projected to
// local planar kilometre coordinates by the same equirectangular formula
// fastmob's own project_local_planar_km uses, so this driver and fastmob
// compare apples-to-apples on identical coordinates) of a small Brightkite
// slice, one movetk::simplification::ChanChin<MovetkGeometryKernel, Wedge>
// run per user, and a minimal hand-rolled JSON writer of the resulting
// kept row indices.
//
// MoveTK's ChanChin::operator() returns an *edge list* (forward-pass wedge
// edges intersected with the mirrored backward-pass wedge edges), not a
// vertex path -- see src-repo/src/include/movetk/simplification/ChanChin.h.
// Reconstructing an actual simplified polyline requires a shortest-path
// search over that edge list, which is exactly what MoveTK's own ImaiIri
// class does when instantiated with ChanChin as its EdgeCreator (see
// src-repo/tests/test_imai_iri.cpp: `ImaiIri<Kernel, ChanChin>`). This
// driver performs that same reconstruction manually (a small BFS) so its
// output is directly comparable to fastmob's chan_chin(), which also
// returns a vertex path rather than a raw edge set.
#include <algorithm>
#include <fstream>
#include <iostream>
#include <map>
#include <queue>
#include <sstream>
#include <string>
#include <vector>

#include "movetk/geom/GeometryInterface.h"
#include "movetk/metric/Norm.h"
#include "movetk/simplification/ChanChin.h"
#include "movetk/utils/GeometryBackendTraits.h"

#include "bench_protocol.hpp"

using MovetkGeometryKernel = typename GeometryKernel::MovetkGeometryKernel;
using Norm = GeometryKernel::Norm;
using Wedge = movetk::geom::Wedge<MovetkGeometryKernel, Norm>;
using ChanChinAlgo = movetk::simplification::ChanChin<MovetkGeometryKernel, Wedge>;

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

// Reconstruct the shortest (fewest-edge) vertex path from 0 to n-1 over the
// edges ChanChin reports feasible, via a small BFS (n is a few dozen points
// per user in this oracle slice, so an adjacency-list BFS is more than fast
// enough).
static std::vector<std::size_t> shortest_path_over_edges(
    const std::vector<std::pair<std::size_t, std::size_t>> &edges, std::size_t n) {
	std::vector<std::vector<std::size_t>> adjacency(n);
	for (auto &edge : edges) {
		adjacency[edge.first].push_back(edge.second);
		adjacency[edge.second].push_back(edge.first);
	}

	std::vector<long> previous(n, -1);
	std::vector<bool> visited(n, false);
	std::queue<std::size_t> queue;
	visited[0] = true;
	queue.push(0);
	while (!queue.empty()) {
		std::size_t u = queue.front();
		queue.pop();
		if (u == n - 1) {
			break;
		}
		for (std::size_t v : adjacency[u]) {
			if (!visited[v]) {
				visited[v] = true;
				previous[v] = static_cast<long>(u);
				queue.push(v);
			}
		}
	}

	std::vector<std::size_t> path;
	long current = static_cast<long>(n - 1);
	while (current != -1) {
		path.push_back(static_cast<std::size_t>(current));
		current = previous[current];
	}
	std::reverse(path.begin(), path.end());
	return path;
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
		std::vector<MovetkGeometryKernel::MovetkPoint> polyline;
		polyline.reserve(user_rows.size());
		for (auto &row : user_rows) {
			polyline.push_back(make_point({row.x_km, row.y_km}));
		}

		std::vector<std::pair<std::size_t, std::size_t>> edges;
		ChanChinAlgo chan_chin(epsilon_km);
		chan_chin(std::begin(polyline), std::end(polyline), std::back_inserter(edges));

		std::vector<std::size_t> kept;
		if (polyline.size() <= 2) {
			for (std::size_t i = 0; i < polyline.size(); ++i) {
				kept.push_back(i);
			}
		} else {
			kept = shortest_path_over_edges(edges, polyline.size());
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
