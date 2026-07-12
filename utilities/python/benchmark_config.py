from enum import Enum
from pathlib import Path


class BenchmarkMode(Enum):
    QUICK = "quick"
    FULL = "full"


class BenchmarkConfig:
    _current_mode = BenchmarkMode.QUICK
    _dataset_root = Path(__file__).resolve().parents[2] / "datasets"
    _quick_sizes = (10, 100, 1000, 10000)
    _full_sizes = (10, 100, 1000, 10000, 100000)

    @classmethod
    def get_current_mode(cls):
        return cls._current_mode

    @classmethod
    def switch_benchmark_mode(cls, mode):
        cls._current_mode = BenchmarkMode(mode)

    @classmethod
    def get_benchmark_sizes(cls):
        if cls._current_mode == BenchmarkMode.FULL:
            return cls._full_sizes
        return cls._quick_sizes

    @classmethod
    def get_dataset_root(cls):
        return cls._dataset_root
