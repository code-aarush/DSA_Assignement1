# DSA Sorting Benchmark Suite

## Overview
- Project objective
- Supported languages
- Implemented algorithms
- Benchmark methodology
- Output generated

## Features
- Multi-language implementations
- External datasets
- Common benchmark framework
- CSV result generation
- Automatic graph generation
- Modular architecture

## Project Structure
Describe every folder and every important file.

## Prerequisites
- C++
- Java
- Python
- CMake
- matplotlib
- PowerShell (Windows)

## Installation
Clone repository
Install dependencies
Build project

## Running the Project

### C++

### Java

### Python

Exactly which commands to execute.

## Generating Benchmark Results

Explain:

BenchmarkRunner

↓

DatasetLoader

↓

Algorithms

↓

SortVerifier

↓

ResultWriter

↓

results/*.csv

## Generating Graphs

python scripts/generate_graphs.py

Output

graphs/

## Folder Documentation

algorithms/

Purpose

Contains pure implementations of all sorting algorithms.

Every algorithm exists independently in

C++

Java

Python

Contains no benchmarking logic.

---

datasets/

Purpose

Stores canonical benchmark datasets.

Organized by input size.

Every language consumes the same datasets.

Contains

10

100

1000

10000

100000

Each directory contains

random.csv

ascending.csv

descending.csv

partial.csv

duplicates.csv

---

utilities/

Purpose

Contains the benchmarking framework.

### BenchmarkRunner

Controls benchmark execution.

Loads datasets.

Calls algorithms.

Measures execution time.

Coordinates the utilities.

---

DatasetLoader

Reads CSV files.

Parses integer arrays.

Returns language-specific containers.

---

BenchmarkConfig

Controls benchmark sizes.

Supports Quick Mode and Full Mode.

Acts as the single configuration source.

---

SortVerifier

Checks

array[i] <= array[i+1]

Prevents invalid benchmark results.

---

ResultWriter

Writes benchmark results.

Produces

cpp_results.csv

java_results.csv

python_results.csv

---

scripts/

Purpose

Contains helper scripts.

Current script

generate_graphs.py

Reads benchmark CSVs.

Generates PNG graphs.

No benchmarking logic exists here.

---

results/

Purpose

Stores benchmark output.

Contains

cpp_results.csv

java_results.csv

python_results.csv

---

graphs/

Purpose

Stores generated benchmark graphs.

Automatically created by

generate_graphs.py

## Build Files

CMakeLists.txt

Purpose

C++ build configuration.

Automatically builds the benchmark executable.

---

build_cpp.ps1

Purpose

Convenience build script for Windows.

Builds the complete C++ benchmark.

## Libraries Used

### C++

- STL
- chrono

### Java

- java.util
- java.io
- System.nanoTime()

### Python

- csv
- pathlib
- shutil (if applicable)
- time
- matplotlib

## Output Files

CSV schema

Language

Algorithm

Size

ExecutionTime(ms)

Graphs

PNG

High resolution

Generated automatically

## Extending the Project

Adding a new algorithm

1.

Create algorithm implementation.

2.

Register with BenchmarkRunner.

3.

Run benchmark.

Adding a new language

1.

Create algorithm implementations.

2.

Implement utilities.

3.

Generate CSV.

## Troubleshooting

CSV not found

BenchmarkRunner not built

Missing matplotlib

Dataset missing

CMake errors

Java compilation errors

Python import errors

## License

Academic use.

Course assignment.
