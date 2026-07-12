package utilities.java;

import java.io.IOException;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

import algorithms.bubble.BubbleSort;
import algorithms.bucket.BucketSort;
import algorithms.heap.HeapSort;
import algorithms.insertion.InsertionSort;
import algorithms.merge.MergeSort;
import algorithms.quick.QuickSort;
import algorithms.radix.RadixSort;
import algorithms.selection.SelectionSort;

public class BenchmarkRunner {
    private static final String LANGUAGE = "Java";

    private interface SortCall {
        void sort(int[] values);
    }

    private static class Algorithm {
        final String name;
        final SortCall sortCall;

        Algorithm(String name, SortCall sortCall) {
            this.name = name;
            this.sortCall = sortCall;
        }
    }

    private static List<Algorithm> algorithms() {
        return Arrays.asList(
            new Algorithm("Bubble", BubbleSort::bubbleSort),
            new Algorithm("Insertion", InsertionSort::insertionSort),
            new Algorithm("Selection", SelectionSort::selectionSort),
            new Algorithm("Merge", values -> {
                if (values.length > 0) {
                    MergeSort.mergeSort(values, 0, values.length - 1);
                }
            }),
            new Algorithm("Quick", values -> {
                if (values.length > 0) {
                    QuickSort.quickSort(values, 0, values.length - 1);
                }
            }),
            new Algorithm("Heap", HeapSort::heapSort),
            new Algorithm("Radix", RadixSort::radixSort),
            new Algorithm("Bucket", BucketSort::bucketSort)
        );
    }

    public static void main(String[] args) {
        DatasetLoader loader = new DatasetLoader(Paths.get(BenchmarkConfig.getDatasetRoot()));
        List<BenchmarkResult> rows = new ArrayList<>();

        for (Algorithm algorithm : algorithms()) {
            for (int size : BenchmarkConfig.getBenchmarkSizes()) {
                try {
                    int[] original = loader.loadRandomDataset(size);
                    int[] workingCopy = Arrays.copyOf(original, original.length);

                    long startTime = System.nanoTime();
                    algorithm.sortCall.sort(workingCopy);
                    long endTime = System.nanoTime();

                    if (!SortVerifier.isSorted(workingCopy)) {
                        System.err.println(
                            "Verification failed: " + LANGUAGE + " " + algorithm.name + " size " + size
                        );
                        continue;
                    }

                    double elapsedMs = (endTime - startTime) / 1_000_000.0;
                    rows.add(new BenchmarkResult(LANGUAGE, algorithm.name, size, elapsedMs));
                    System.out.printf("%s,%s,%d,%.6f%n", LANGUAGE, algorithm.name, size, elapsedMs);
                } catch (IOException | RuntimeException exception) {
                    System.err.println(
                        "Benchmark skipped: " + LANGUAGE + " " + algorithm.name + " size " + size
                            + ": " + exception.getMessage()
                    );
                }
            }
        }

        try {
            new ResultWriter("java_results.csv").write(rows);
            System.out.println("Recorded " + rows.size() + " benchmark rows in java_results.csv");
        } catch (IOException exception) {
            System.err.println("Unable to write results file: " + exception.getMessage());
        }
    }
}
