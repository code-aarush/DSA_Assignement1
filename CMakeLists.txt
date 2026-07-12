cmake_minimum_required(VERSION 3.16)

project(DSA_Benchmark LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_SOURCE_DIR})

add_executable(cpp_benchmark
    utilities/cpp/BenchmarkRunner.cpp
    utilities/cpp/BenchmarkConfig.cpp
    utilities/cpp/DatasetLoader.cpp
    utilities/cpp/ResultWriter.cpp
    utilities/cpp/SortVerifier.cpp
    algorithms/bubble/bubble_sort.cpp
    algorithms/bucket/bucket_sort.cpp
    algorithms/heap/heap_sort.cpp
    algorithms/insertion/insertion_sort.cpp
    algorithms/merge/merge_sort.cpp
    algorithms/quick/quick_sort.cpp
    algorithms/radix/radix_sort.cpp
    algorithms/selection/selection_sort.cpp
)
