package utilities.java;

import java.io.BufferedReader;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;

public class DatasetLoader {
    private final Path datasetRoot;

    public DatasetLoader() {
        this(Paths.get("datasets"));
    }

    public DatasetLoader(Path datasetRoot) {
        this.datasetRoot = datasetRoot;
    }

    public int[] loadRandomDataset(int size) throws IOException {
        return loadCsv(datasetRoot.resolve(Integer.toString(size)).resolve("random.csv"));
    }

    public int[] loadCsv(Path path) throws IOException {
        if (!Files.exists(path)) {
            throw new IOException("Missing dataset: " + path);
        }

        List<Integer> values = new ArrayList<>();

        try (BufferedReader reader = Files.newBufferedReader(path)) {
            String line;
            int lineNumber = 0;

            while ((line = reader.readLine()) != null) {
                lineNumber++;
                if (line.trim().isEmpty()) {
                    continue;
                }

                String[] cells = line.split(",", 2);
                try {
                    values.add(Integer.parseInt(cells[0].trim()));
                } catch (NumberFormatException exception) {
                    throw new IOException("Invalid integer in " + path + " at line " + lineNumber, exception);
                }
            }
        }

        int[] result = new int[values.size()];
        for (int index = 0; index < values.size(); index++) {
            result[index] = values.get(index);
        }

        return result;
    }
}
