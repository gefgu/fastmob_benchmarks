// simplify benchmark: baseline (read-only), for MoveTK.
//
// Same CSV format and hand-rolled parse as simplify_douglas_peucker.cpp /
// simplify_imai_iri.cpp / simplify_chan_chin.cpp's read_csv, minus the
// MoveTK simplification call itself.
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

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
	if (argc < 2) {
		std::cerr << "usage: " << argv[0] << " <csv path>\n";
		return 1;
	}
	auto rows = read_csv(argv[1]);
	std::cout << rows.size() << "\n";
	return 0;
}
