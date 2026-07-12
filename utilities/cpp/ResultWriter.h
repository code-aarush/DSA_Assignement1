#ifndef RESULT_WRITER_H
#define RESULT_WRITER_H

#include <string>
#include <vector>

struct BenchmarkResult {
    std::string language;
    std::string algorithm;
    int size;
    double executionTimeMs;
};

class ResultWriter {
public:
    explicit ResultWriter(std::string outputPath);
    void write(const std::vector<BenchmarkResult>& rows) const;

private:
    std::string outputPath;
};

#endif
