from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_ROOT = PROJECT_ROOT / "datasets"
SIZES = (10, 100, 1000, 10000, 100000)
DATASET_TYPES = ("random", "ascending", "descending", "partial", "duplicates")
BASE_SEED = 20260712


def random_values(size: int, rng: random.Random) -> list[int]:
    return [rng.randint(0, size * 10) for _ in range(size)]


def ascending_values(size: int) -> list[int]:
    return list(range(size))


def descending_values(size: int) -> list[int]:
    return list(range(size - 1, -1, -1))


def partial_values(size: int, rng: random.Random) -> list[int]:
    values = ascending_values(size)
    shuffled_count = max(1, int(size * 0.05))
    sorted_prefix = values[:-shuffled_count]
    shuffled_tail = values[-shuffled_count:]
    rng.shuffle(shuffled_tail)
    return sorted_prefix + shuffled_tail


def duplicate_values(size: int, rng: random.Random) -> list[int]:
    duplicate_range = max(10, size // 100)
    return [rng.randint(0, duplicate_range - 1) for _ in range(size)]


def values_for(dataset_type: str, size: int) -> list[int]:
    rng = random.Random(f"{BASE_SEED}:{size}:{dataset_type}")

    if dataset_type == "random":
        return random_values(size, rng)
    if dataset_type == "ascending":
        return ascending_values(size)
    if dataset_type == "descending":
        return descending_values(size)
    if dataset_type == "partial":
        return partial_values(size, rng)
    if dataset_type == "duplicates":
        return duplicate_values(size, rng)

    raise ValueError(f"Unsupported dataset type: {dataset_type}")


def dataset_path(size: int, dataset_type: str) -> Path:
    return DATASET_ROOT / str(size) / f"{dataset_type}.csv"


def write_dataset(size: int, dataset_type: str, values: list[int]) -> None:
    path = dataset_path(size, dataset_type)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as dataset_file:
        writer = csv.writer(dataset_file)
        for value in values:
            writer.writerow([value])


def read_dataset(size: int, dataset_type: str) -> list[int]:
    path = dataset_path(size, dataset_type)

    with path.open("r", newline="", encoding="utf-8") as dataset_file:
        reader = csv.reader(dataset_file)
        return [int(row[0]) for row in reader if row]


def sorted_pair_ratio(values: list[int]) -> float:
    if len(values) < 2:
        return 1.0

    sorted_pairs = sum(
        1 for index in range(len(values) - 1) if values[index] <= values[index + 1]
    )
    return sorted_pairs / (len(values) - 1)


def validate_dataset(size: int, dataset_type: str, values: list[int]) -> None:
    if len(values) != size:
        raise ValueError(
            f"{dataset_path(size, dataset_type)} contains {len(values)} values; expected {size}"
        )

    if dataset_type == "ascending" and values != sorted(values):
        raise ValueError(f"{dataset_path(size, dataset_type)} is not ascending")

    if dataset_type == "descending" and values != sorted(values, reverse=True):
        raise ValueError(f"{dataset_path(size, dataset_type)} is not descending")

    if dataset_type == "partial" and sorted_pair_ratio(values) < 0.90:
        raise ValueError(
            f"{dataset_path(size, dataset_type)} is less than 90% sorted by adjacent pairs"
        )

    if dataset_type == "duplicates" and len(set(values)) == len(values):
        raise ValueError(f"{dataset_path(size, dataset_type)} does not contain repeats")


def generate_all() -> None:
    for size in SIZES:
        for dataset_type in DATASET_TYPES:
            write_dataset(size, dataset_type, values_for(dataset_type, size))


def validate_all() -> None:
    for size in SIZES:
        for dataset_type in DATASET_TYPES:
            validate_dataset(size, dataset_type, read_dataset(size, dataset_type))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate and validate canonical sorting benchmark datasets."
    )
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Validate existing datasets without regenerating them.",
    )
    args = parser.parse_args()

    if not args.validate_only:
        generate_all()

    validate_all()
    print(f"Validated {len(SIZES) * len(DATASET_TYPES)} canonical datasets.")


if __name__ == "__main__":
    main()
