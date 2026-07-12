#include "BenchmarkConfig.h"

BenchmarkMode BenchmarkConfig::currentMode = BenchmarkMode::Quick;

BenchmarkMode BenchmarkConfig::getCurrentMode() {
    return currentMode;
}

void BenchmarkConfig::switchBenchmarkMode(BenchmarkMode mode) {
    currentMode = mode;
}

std::vector<int> BenchmarkConfig::getBenchmarkSizes() {
    if (currentMode == BenchmarkMode::Full) {
        return {10, 100, 1000, 10000, 100000};
    }

    return {10, 100, 1000, 10000};
}

std::string BenchmarkConfig::getDatasetRoot() {
    return "datasets";
}
