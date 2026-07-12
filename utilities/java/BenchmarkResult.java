package utilities.java;

public class BenchmarkResult {
    public final String language;
    public final String algorithm;
    public final int size;
    public final double executionTimeMs;

    public BenchmarkResult(String language, String algorithm, int size, double executionTimeMs) {
        this.language = language;
        this.algorithm = algorithm;
        this.size = size;
        this.executionTimeMs = executionTimeMs;
    }
}
