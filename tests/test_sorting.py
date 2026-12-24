import pytest

from algorithms.sorting import insertion_sort, quick_sort


@pytest.mark.parametrize("sort", [insertion_sort, quick_sort])
def test_sorting(sort):
    for arr in ([3, -1, 2, 3, 0], [], [5], [1, 2, 3], [3, 2, 1]):
        original = arr.copy()

        assert sort(arr) == sorted(original)
        assert arr == original  # Sorting must not modify the source list.


@pytest.mark.parametrize("sort", [insertion_sort, quick_sort])
def test_invalid_input(sort):
    with pytest.raises(TypeError):
        sort("not a list")

    with pytest.raises(TypeError):
        sort([1, "two"])


@pytest.mark.parametrize("sort", [insertion_sort, quick_sort])
def test_equal_elements(sort):
    arr = [7] * 100

    assert sort(arr) == arr
    assert arr == [7] * 100
