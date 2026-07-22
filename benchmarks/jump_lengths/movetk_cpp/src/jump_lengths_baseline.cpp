// jump_lengths benchmark: baseline (read-only), for MoveTK.
//
// Hand-rolled CSV parse into plain arrays -- no distance computation, no
// MoveTK dependency at all. Isolates pure I/O + basic type parsing, the
// same thing baseline_pandas.py isolates for the 7 Python libraries.
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Row {
	std::string user;
	std::string check_in_time;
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
		rows.push_back({user, check_in_time, std::stod(lat_s), std::stod(lon_s)});
	}

	std::cout << rows.size() << "\n";
	return 0;
}
