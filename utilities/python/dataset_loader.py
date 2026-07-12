import csv
from pathlib import Path


class DatasetLoader:
    def __init__(self, dataset_root=None):
        project_root = Path(__file__).resolve().parents[2]
        self.dataset_root = Path(dataset_root) if dataset_root else project_root / "datasets"

    def load_random_dataset(self, size):
        path = self.dataset_root / str(size) / "random.csv"
        return self.load_csv(path)

    def load_csv(self, path):
        values = []

        try:
            with Path(path).open("r", newline="", encoding="utf-8") as dataset_file:
                reader = csv.reader(dataset_file)
                for line_number, row in enumerate(reader, start=1):
                    if not row:
                        continue
                    try:
                        values.append(int(row[0]))
                    except ValueError as exc:
                        raise ValueError(f"Invalid integer in {path} at line {line_number}") from exc
        except FileNotFoundError as exc:
            raise FileNotFoundError(f"Missing dataset: {path}") from exc
        except OSError as exc:
            raise OSError(f"Unable to read dataset: {path}") from exc

        return values
