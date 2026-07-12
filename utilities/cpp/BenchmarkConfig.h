#ifndef BENCHMARK_CONFIG_H
#define BENCHMARK_CONFIG_H

#include <string>
#include <vector>

enum class BenchmarkMode {
    Quick,
    Full
};

class BenchmarkConfig {
public:
    static BenchmarkMode getCurrentMode();
    static void switchBenchmarkMode(BenchmarkMode mode);
    static std::vector<int> getBenchmarkSizes();
    static std::string getDatasetRoot();

private:
    static BenchmarkMode currentMode;
};

#endif
