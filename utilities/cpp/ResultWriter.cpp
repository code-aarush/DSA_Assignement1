#include "ResultWriter.h"

#include <fstream>
#include <iomanip>
#include <stdexcept>
#include <utility>

ResultWriter::ResultWriter(std::string outputPath)
    : outputPath(std::move(outputPath)) {}

void ResultWriter::write(const std::vector<BenchmarkResult>& rows) const {
    std::ofstream output(outputPath);
    if (!output.is_open()) {
        throw std::runtime_error("Unable to write results file: " + outputPath);
    }

    output << "Language,Algorithm,Size,ExecutionTime(ms)\n";

    for (const BenchmarkResult& row : rows) {
        output << row.language << ","
               << row.algorithm << ","
               << row.size << ","
               << std::fixed << std::setprecision(6) << row.executionTimeMs << "\n";
    }
}
