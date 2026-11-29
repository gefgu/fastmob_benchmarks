// In-driver measurement for the C++ benchmark drivers (METHODOLOGY.md sections 3, 4 and 9).
//
//   auto probe = bench::begin();   // after the input is loaded, immediately before the operation
//   ... operation ...
//   bench::end(probe);             // immediately after the operation, before any output is written
//
// begin() returns freed heap to the OS, reads VmRSS, then resets the kernel's peak-RSS counter
// (echo 5 > /proc/self/clear_refs); end() reads VmHWM and prints one machine-readable line to stderr:
//   __FASTMOB_CPP_BENCH__={"elapsed_seconds":..,"rss_before_kb":..,"peak_rss_kb":..}
// The driver process is run N times by the Python runner (cold, one call per process): compiled code has no
// JIT warm-up, so process-level repetition is the C++ analogue of the Python warm-up + iterations.
#pragma once

#include <malloc.h>

#include <chrono>
#include <cstdio>
#include <fstream>
#include <string>

namespace bench {

inline long status_kb(const std::string &field) {
	std::ifstream status("/proc/self/status");
	std::string line;
	while (std::getline(status, line)) {
		if (line.rfind(field + ":", 0) == 0) {
			return std::stol(line.substr(field.size() + 1));
		}
	}
	return -1;
}

struct Probe {
	std::chrono::steady_clock::time_point start;
	long rss_before_kb;
};

inline Probe begin() {
	malloc_trim(0);
	long before = status_kb("VmRSS");
	{
		std::ofstream clear_refs("/proc/self/clear_refs");
		clear_refs << "5";
	}
	return Probe{std::chrono::steady_clock::now(), before};
}

inline void end(const Probe &probe) {
	auto stop = std::chrono::steady_clock::now();
	long peak = status_kb("VmHWM");
	double seconds = std::chrono::duration<double>(stop - probe.start).count();
	std::fprintf(stderr,
	             "__FASTMOB_CPP_BENCH__={\"elapsed_seconds\":%.9f,\"rss_before_kb\":%ld,\"peak_rss_kb\":%ld}\n",
	             seconds, probe.rss_before_kb, peak);
}

}  // namespace bench
