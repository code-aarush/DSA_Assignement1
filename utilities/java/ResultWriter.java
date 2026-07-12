package utilities.java;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;
import java.util.Locale;

public class ResultWriter {
    private final Path outputPath;

    public ResultWriter(String outputPath) {
        this.outputPath = Paths.get(outputPath);
    }

    public void write(List<BenchmarkResult> rows) throws IOException {
        Path parent = outputPath.getParent();
        if (parent != null) {
            Files.createDirectories(parent);
        }

        try (BufferedWriter writer = Files.newBufferedWriter(outputPath)) {
            writer.write("Language,Algorithm,Size,ExecutionTime(ms)");
            writer.newLine();

            for (BenchmarkResult row : rows) {
                writer.write(String.format(
                    Locale.US,
                    "%s,%s,%d,%.6f",
                    row.language,
                    row.algorithm,
                    row.size,
                    row.executionTimeMs
                ));
                writer.newLine();
            }
        }
    }
}
