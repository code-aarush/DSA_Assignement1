#ifndef DATASET_LOADER_H
#define DATASET_LOADER_H

#include <string>
#include <vector>

class DatasetLoader {
public:
    explicit DatasetLoader(std::string datasetRoot = "datasets");

    std::vector<int> loadRandomDataset(int size) const;
    std::vector<int> loadCsv(const std::string& path) const;

private:
    std::string datasetRoot;
};

#endif
