import pytest

from algorithms.generators import (
    generate_random_list,
    generate_random_sorted_list,
    generate_random_reversed_list,
    generate_random_nearly_sorted_list,
    generate_random_list_with_duplicates,
)


def test_random_list() -> None:
    """Checks the length, value range, and effect of different seeds."""
    arr = generate_random_list(20, seed=42)

    assert len(arr) == 20
    assert all(0 <= x < 1 for x in arr)
    assert arr != generate_random_list(20, seed=48)


def test_sorted_and_reversed_lists() -> None:
    """Checks that generated lists are sorted in the expected order."""
    arr = generate_random_list(20, seed=42)

    assert generate_random_sorted_list(20, seed=42) == sorted(arr)
    assert generate_random_reversed_list(20, seed=42) == sorted(
        arr, reverse=True
    )


def test_nearly_sorted_list() -> None:
    """Checks that adjacent swaps preserve values and are reproducible."""
    expected = generate_random_sorted_list(20, seed=42)
    arr = generate_random_nearly_sorted_list(20, seed=42)

    assert sorted(arr) == expected
    assert arr == generate_random_nearly_sorted_list(20, seed=42)
    assert (
        generate_random_nearly_sorted_list(20, seed=42, disorder_fraction=0)
        == expected
    )


def test_list_with_duplicates() -> None:
    """Checks the length, unique element count, and reproducibility."""
    arr = generate_random_list_with_duplicates(10, seed=42, duplicate_fraction=0.3)

    assert len(arr) == 10
    assert all(0 <= x < 1 for x in arr)
    assert len(set(arr)) == 7
    assert arr == generate_random_list_with_duplicates(
        10, seed=42, duplicate_fraction=0.3
    )


def test_empty_lists() -> None:
    """Checks that all generators return empty lists for size zero."""
    for generate in (
        generate_random_list,
        generate_random_sorted_list,
        generate_random_reversed_list,
        generate_random_nearly_sorted_list,
        generate_random_list_with_duplicates,
    ):
        assert generate(0, seed=42) == []


def test_invalid_parameters() -> None:
    """Checks that invalid generator parameters raise ValueError."""
    with pytest.raises(ValueError):
        generate_random_list(-1)

    with pytest.raises(ValueError):
        generate_random_nearly_sorted_list(10, disorder_fraction=-0.1)

    with pytest.raises(ValueError):
        generate_random_list_with_duplicates(10, duplicate_fraction=1.1)


def test_duplicate_fraction_boundaries() -> None:
    """Checks duplicate generation with fractions of zero and one."""
    no_duplicates = generate_random_list_with_duplicates(
        10, seed=42, duplicate_fraction=0
    )
    all_equal = generate_random_list_with_duplicates(
        10, seed=42, duplicate_fraction=1
    )

    assert len(no_duplicates) == 10
    assert len(set(no_duplicates)) == 10
    assert len(all_equal) == 10
    assert len(set(all_equal)) == 1
