import csv
from pathlib import Path


class ResultWriter:
    def __init__(self, output_path):
        self.output_path = Path(output_path)

    def write(self, rows):
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        with self.output_path.open("w", newline="", encoding="utf-8") as results_file:
            writer = csv.writer(results_file)
            writer.writerow(["Language", "Algorithm", "Size", "ExecutionTime(ms)"])
            writer.writerows(rows)
