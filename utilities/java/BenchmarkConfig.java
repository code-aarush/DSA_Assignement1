package utilities.java;

public class BenchmarkConfig {
    public enum BenchmarkMode {
        QUICK,
        FULL
    }

    private static BenchmarkMode currentMode = BenchmarkMode.QUICK;
    private static final String DATASET_ROOT = "datasets";
    private static final int[] QUICK_SIZES = {10, 100, 1000, 10000};
    private static final int[] FULL_SIZES = {10, 100, 1000, 10000, 100000};

    public static BenchmarkMode getCurrentMode() {
        return currentMode;
    }

    public static void switchBenchmarkMode(BenchmarkMode mode) {
        currentMode = mode;
    }

    public static int[] getBenchmarkSizes() {
        if (currentMode == BenchmarkMode.FULL) {
            return FULL_SIZES.clone();
        }

        return QUICK_SIZES.clone();
    }

    public static String getDatasetRoot() {
        return DATASET_ROOT;
    }
}
