#include "BenchmarkConfig.h"
#include "DatasetLoader.h"
#include "ResultWriter.h"
#include "SortVerifier.h"

#include <chrono>
#include <functional>
#include <iostream>
#include <string>
#include <vector>

void bubbleSort(std::vector<int>& arr, int n);
void bucketSort(std::vector<int>& arr, int n);
void heapSort(std::vector<int>& arr, int n);
void insertionSort(std::vector<int>& arr, int n);
void mergeSort(std::vector<int>& arr, int left, int right);
void quickSort(std::vector<int>& arr, int low, int high);
void radixSort(std::vector<int>& arr, int n);
void selectionSort(int arr[], int n);

namespace {
const std::string LANGUAGE = "C++";

struct Algorithm {
    std::string name;
    std::function<void(std::vector<int>&)> sort;
};

std::vector<Algorithm> algorithms() {
    return {
        {"Bubble", [](std::vector<int>& values) { bubbleSort(values, static_cast<int>(values.size())); }},
        {"Insertion", [](std::vector<int>& values) { insertionSort(values, static_cast<int>(values.size())); }},
        {"Selection", [](std::vector<int>& values) {
             selectionSort(values.data(), static_cast<int>(values.size()));
         }},
        {"Merge", [](std::vector<int>& values) {
             if (!values.empty()) {
                 mergeSort(values, 0, static_cast<int>(values.size()) - 1);
             }
         }},
        {"Quick", [](std::vector<int>& values) {
             if (!values.empty()) {
                 quickSort(values, 0, static_cast<int>(values.size()) - 1);
             }
         }},
        {"Heap", [](std::vector<int>& values) { heapSort(values, static_cast<int>(values.size())); }},
        {"Radix", [](std::vector<int>& values) { radixSort(values, static_cast<int>(values.size())); }},
        {"Bucket", [](std::vector<int>& values) { bucketSort(values, static_cast<int>(values.size())); }},
    };
}
}

int main() {
    DatasetLoader loader(BenchmarkConfig::getDatasetRoot());
    std::vector<BenchmarkResult> rows;

    for (const Algorithm& algorithm : algorithms()) {
        for (int size : BenchmarkConfig::getBenchmarkSizes()) {
            try {
                std::vector<int> original = loader.loadRandomDataset(size);
                std::vector<int> workingCopy = original;

                auto start = std::chrono::high_resolution_clock::now();
                algorithm.sort(workingCopy);
                auto end = std::chrono::high_resolution_clock::now();

                if (!SortVerifier::isSorted(workingCopy)) {
                    std::cerr << "Verification failed: " << LANGUAGE << " "
                              << algorithm.name << " size " << size << "\n";
                    continue;
                }

                std::chrono::duration<double, std::milli> elapsed = end - start;
                rows.push_back({LANGUAGE, algorithm.name, size, elapsed.count()});
                std::cout << LANGUAGE << "," << algorithm.name << ","
                          << size << "," << elapsed.count() << "\n";
            } catch (const std::exception& exception) {
                std::cerr << "Benchmark skipped: " << LANGUAGE << " "
                          << algorithm.name << " size " << size << ": "
                          << exception.what() << "\n";
            }
        }
    }

    try {
        ResultWriter("cpp_results.csv").write(rows);
        std::cout << "Recorded " << rows.size() << " benchmark rows in cpp_results.csv\n";
    } catch (const std::exception& exception) {
        std::cerr << exception.what() << "\n";
        return 1;
    }

    return 0;
}
