$ErrorActionPreference = "Stop"

$sources = @(
    "utilities/cpp/BenchmarkRunner.cpp",
    "utilities/cpp/BenchmarkConfig.cpp",
    "utilities/cpp/DatasetLoader.cpp",
    "utilities/cpp/ResultWriter.cpp",
    "utilities/cpp/SortVerifier.cpp",
    "algorithms/bubble/bubble_sort.cpp",
    "algorithms/bucket/bucket_sort.cpp",
    "algorithms/heap/heap_sort.cpp",
    "algorithms/insertion/insertion_sort.cpp",
    "algorithms/merge/merge_sort.cpp",
    "algorithms/quick/quick_sort.cpp",
    "algorithms/radix/radix_sort.cpp",
    "algorithms/selection/selection_sort.cpp"
)

g++ -std=c++17 @sources -o cpp_benchmark.exe
