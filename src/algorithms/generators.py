from random import Random


def _validate_size(n: int) -> None:
    if not isinstance(n, int):
        raise TypeError("Expected an integer")

    if n < 0:
        raise ValueError("List size cannot be negative")


def generate_random_list(n: int, seed: int | None = None) -> list[float]:
    """Generates a list of n random numbers between 0 and 1."""
    _validate_size(n)

    rng = Random(seed)

    return [rng.random() for _ in range(n)]


def generate_random_sorted_list(n: int, seed: int | None = None) -> list[float]:
    """Generates a sorted list of n random numbers."""
    return sorted(generate_random_list(n, seed))


def generate_random_reversed_list(n: int, seed: int | None = None) -> list[float]:
    """Generates a list sorted in descending order."""
    return generate_random_sorted_list(n, seed)[::-1]


def generate_random_nearly_sorted_list(
    n: int, seed: int | None = None, disorder_fraction: float = 0.1
) -> list[float]:
    """Generates a nearly sorted list using adjacent swaps."""
    _validate_size(n)

    if not 0 <= disorder_fraction <= 1:
        raise ValueError("disorder_fraction must be between 0 and 1")

    rng = Random(seed)
    sorted_list = sorted(rng.random() for _ in range(n))

    if n <= 1:
        return sorted_list

    num_swaps = int(n * disorder_fraction)

    for _ in range(num_swaps):
        i = rng.randrange(n - 1)

        sorted_list[i], sorted_list[i + 1] = (
            sorted_list[i + 1], sorted_list[i]
        )

    return sorted_list


def generate_random_list_with_duplicates(
    n: int, seed: int | None = None, duplicate_fraction: float = 0.9
) -> list[float]:
    """Generates a random list with a large number of duplicates."""
    _validate_size(n)

    if not 0 <= duplicate_fraction <= 1:
        raise ValueError("duplicate_fraction must be between 0 and 1")

    if n == 0:
        return []

    rng = Random(seed)

    unique_count = max(1, n - int(n * duplicate_fraction))
    unique_numbers = [rng.random() for _ in range(unique_count)]

    duplicates_count = n - unique_count
    duplicates = [
        rng.choice(unique_numbers)
        for _ in range(duplicates_count)
    ]

    result = unique_numbers + duplicates
    rng.shuffle(result)

    return result