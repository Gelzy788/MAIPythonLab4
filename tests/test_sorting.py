from collections.abc import Callable

import pytest

from algorithms.sorting import insertion_sort, quick_sort


@pytest.mark.parametrize("sort", [insertion_sort, quick_sort])
def test_sorting(sort: Callable[[list], list]) -> None:
    """Checks sorting correctness and preservation of the original list."""
    for arr in ([3, -1, 2, 3, 0], [], [5], [1, 2, 3], [3, 2, 1]):
        original = arr.copy()

        assert sort(arr) == sorted(original)
        assert arr == original  # Sorting must not modify the source list.


@pytest.mark.parametrize("sort", [insertion_sort, quick_sort])
def test_invalid_input(sort: Callable[[list], list]) -> None:
    """Checks that invalid input and incomparable elements raise TypeError."""
    with pytest.raises(TypeError):
        sort("not a list")

    with pytest.raises(TypeError):
        sort([1, "two"])


@pytest.mark.parametrize("sort", [insertion_sort, quick_sort])
def test_equal_elements(sort: Callable[[list], list]) -> None:
    """Checks sorting of a list containing only equal elements."""
    arr = [7] * 100

    assert sort(arr) == arr
    assert arr == [7] * 100
