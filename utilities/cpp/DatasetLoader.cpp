#include "DatasetLoader.h"

#include <fstream>
#include <sstream>
#include <stdexcept>
#include <utility>

DatasetLoader::DatasetLoader(std::string datasetRoot)
    : datasetRoot(std::move(datasetRoot)) {}

std::vector<int> DatasetLoader::loadRandomDataset(int size) const {
    return loadCsv(datasetRoot + "/" + std::to_string(size) + "/random.csv");
}

std::vector<int> DatasetLoader::loadCsv(const std::string& path) const {
    std::ifstream input(path);
    if (!input.is_open()) {
        throw std::runtime_error("Missing or unreadable dataset: " + path);
    }

    std::vector<int> values;
    std::string line;
    int lineNumber = 0;

    while (std::getline(input, line)) {
        lineNumber++;
        if (line.empty()) {
            continue;
        }

        std::stringstream stream(line);
        std::string cell;
        std::getline(stream, cell, ',');

        try {
            values.push_back(std::stoi(cell));
        } catch (const std::exception&) {
            throw std::runtime_error(
                "Invalid integer in " + path + " at line " + std::to_string(lineNumber)
            );
        }
    }

    return values;
}
