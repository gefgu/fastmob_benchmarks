// outlier-detection benchmark: baseline (read-only), for MoveTK.
//
// Same CSV format and hand-rolled parse as outliers_greedy.cpp /
// outliers_smart_greedy.cpp / outliers_zheng.cpp's read_csv, minus the
// MoveTK outlier-detection call itself -- isolates pure I/O + basic type
// parsing, matching jump_lengths_baseline.cpp's role for the jump_lengths
// suite.
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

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
	if (argc < 2) {
		std::cerr << "usage: " << argv[0] << " <csv path>\n";
		return 1;
	}
	auto rows = read_csv(argv[1]);
	std::cout << rows.size() << "\n";
	return 0;
}
