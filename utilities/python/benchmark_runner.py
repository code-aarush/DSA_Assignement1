import sys
import time
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from algorithms.bubble.bubble_sort import bubble_sort
from algorithms.bucket.bucket_sort import bucket_sort
from algorithms.heap.heap_sort import heap_sort
from algorithms.insertion.insertion_sort import insertion_sort
from algorithms.merge.merge_sort import merge_sort
from algorithms.quick.quick_sort import quick_sort
from algorithms.radix.radix_sort import radix_sort
from algorithms.selection.selection_sort import selection_sort
from utilities.python.benchmark_config import BenchmarkConfig
from utilities.python.dataset_loader import DatasetLoader
from utilities.python.result_writer import ResultWriter
from utilities.python.sort_verifier import is_sorted


LANGUAGE = "Python"
ALGORITHMS = (
    ("Bubble", bubble_sort),
    ("Insertion", insertion_sort),
    ("Selection", selection_sort),
    ("Merge", merge_sort),
    ("Quick", quick_sort),
    ("Heap", heap_sort),
    ("Radix", radix_sort),
    ("Bucket", bucket_sort),
)


def run_benchmark():
    loader = DatasetLoader(BenchmarkConfig.get_dataset_root())
    rows = []

    for algorithm_name, sort_function in ALGORITHMS:
        for size in BenchmarkConfig.get_benchmark_sizes():
            try:
                original = loader.load_random_dataset(size)
                working_copy = original.copy()

                start_time = time.perf_counter()
                sort_function(working_copy)
                end_time = time.perf_counter()

                if not is_sorted(working_copy):
                    print(
                        f"Verification failed: {LANGUAGE} {algorithm_name} size {size}",
                        file=sys.stderr,
                    )
                    continue

                elapsed_ms = (end_time - start_time) * 1000
                rows.append([LANGUAGE, algorithm_name, size, f"{elapsed_ms:.6f}"])
                print(f"{LANGUAGE},{algorithm_name},{size},{elapsed_ms:.6f}")
            except Exception as exc:
                print(
                    f"Benchmark skipped: {LANGUAGE} {algorithm_name} size {size}: {exc}",
                    file=sys.stderr,
                )

    output_path = PROJECT_ROOT / "python_results.csv"
    ResultWriter(output_path).write(rows)
    return rows


def main():
    rows = run_benchmark()
    print(f"Recorded {len(rows)} benchmark rows in {PROJECT_ROOT / 'python_results.csv'}")


if __name__ == "__main__":
    main()
