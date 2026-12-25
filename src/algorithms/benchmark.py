from time import perf_counter
from statistics import mean, median
from pathlib import Path
import csv
from collections.abc import Callable, Iterable

from algorithms.sorting import insertion_sort, quick_sort
from algorithms.generators import (
    generate_random_list,
    generate_random_sorted_list,
    generate_random_reversed_list,
    generate_random_nearly_sorted_list,
    generate_random_list_with_duplicates,
)


ALGORITHMS = {
    "Insertion Sort": insertion_sort,
    "Quick Sort": quick_sort,
}

GENERATORS = {
    "Random": generate_random_list,
    "Sorted": generate_random_sorted_list,
    "Reversed": generate_random_reversed_list,
    "Nearly sorted": generate_random_nearly_sorted_list,
    "With duplicates": generate_random_list_with_duplicates,
}


def benchmark(
    sort_function: Callable[[list], list], arr: list, repeats: int = 5
) -> dict[str, float]:
    """Measures the performance of a sorting algorithm."""

    if repeats < 1:
        raise ValueError("Repeats must be positive")

    times = []
    expected = sorted(arr)

    for _ in range(repeats):
        data = arr.copy()

        start = perf_counter()
        result = sort_function(data)
        elapsed = (perf_counter() - start) * 1000

        if result != expected:
            raise ValueError(
                f"{sort_function.__name__} returned an incorrect result"
            )

        times.append(elapsed)

    return {
        "mean_ms": mean(times),
        "median_ms": median(times),
        "min_ms": min(times),
        "max_ms": max(times),
    }


def run_benchmarks(
    sizes: Iterable[int], repeats: int = 5, seed: int | None = 42
) -> list[dict[str, str | int | float]]:
    """Runs benchmarks for all algorithms and data types."""

    results = []

    for size in sizes:
        for data_type, generator in GENERATORS.items():
            arr = generator(size, seed=seed)

            for algorithm_name, algorithm in ALGORITHMS.items():
                stats = benchmark(algorithm, arr, repeats)

                results.append({
                    "algorithm": algorithm_name,
                    "data_type": data_type,
                    "size": size,
                    **stats,
                })

    return results


def print_results(results: Iterable[dict[str, str | int | float]]) -> None:
    """Prints benchmark results as a formatted table."""

    print(
        f"{'Algorithm':<18}"
        f"{'Data type':<18}"
        f"{'Size':>8}"
        f"{'Mean (ms)':>12}"
        f"{'Median (ms)':>14}"
    )

    print("-" * 70)

    for result in results:
        print(
            f"{result['algorithm']:<18}"
            f"{result['data_type']:<18}"
            f"{result['size']:>8}"
            f"{result['mean_ms']:>12.4f}"
            f"{result['median_ms']:>14.4f}"
        )


def save_results(
    results: Iterable[dict[str, str | int | float]],
    filename: str | Path = "results/benchmark.csv",
) -> None:
    """Saves benchmark results to a CSV file.

    Raises FileNotFoundError if the destination directory does not exist.
    """

    fieldnames = [
        "algorithm",
        "data_type",
        "size",
        "mean_ms",
        "median_ms",
        "min_ms",
        "max_ms",
    ]

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Output directory does not exist: {Path(filename).parent}"
        ) from None


def main() -> None:
    """Runs benchmarks, prints the results, and saves them to a CSV file."""
    sizes = [100, 500, 1000, 2000, 5000]

    results = run_benchmarks(
        sizes=sizes,
        repeats=5,
        seed=42,
    )

    print_results(results)
    save_results(results)


if __name__ == "__main__":
    main()
