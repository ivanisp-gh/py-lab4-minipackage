import csv
from statistics import median
from time import perf_counter

from algopack import datasets
from algopack.sorting import insertion_sort, merge_sort


def _measure(sort, numbers, repeats):
    times = []
    for _ in range(repeats):
        sample = numbers[:]
        start = perf_counter()
        sort(sample)
        elapsed = perf_counter() - start
        times.append(elapsed * 1000)
    return median(times)


def benchmark(filename):
    generators = [
        ("random", datasets.random_numbers),
        ("sorted", datasets.sorted_numbers),
        ("reverse", datasets.reverse_numbers),
        ("nearly_sorted", datasets.nearly_sorted_numbers),
        ("duplicates", datasets.duplicate_numbers),
    ]
    repeats = 5
    rows = [["dataset", "size", "algorithm", "repeats", "median_ms"]]

    for name, make_numbers in generators:
        for size in (100, 1000, 10000):
            numbers = make_numbers(size, seed=42)
            for sort in (insertion_sort, merge_sort):
                milliseconds = _measure(sort, numbers, repeats)
                rows.append([name, size, sort.__name__, repeats, f"{milliseconds:.6f}"])

    with open(filename, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)
