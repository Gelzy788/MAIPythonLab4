from collections.abc import Callable

import pytest

from algorithms.traversal import flatten_recursive, flatten_iterative


@pytest.mark.parametrize("flatten", [flatten_recursive, flatten_iterative])
def test_flatten(flatten: Callable[[list], list]) -> None:
    arr = [1, [2, [3, 4], []], 5]

    assert flatten(arr) == [1, 2, 3, 4, 5]
    assert arr == [1, [2, [3, 4], []], 5]
    assert flatten([]) == []
    assert flatten([1, 2, 3]) == [1, 2, 3]
    assert flatten([1, (2, 3)]) == [1, (2, 3)]


@pytest.mark.parametrize("flatten", [flatten_recursive, flatten_iterative])
def test_invalid_input(flatten: Callable[[list], list]) -> None:
    with pytest.raises(TypeError):
        flatten("not a list")

    with pytest.raises(TypeError):
        flatten((1, 2, 3))


@pytest.mark.parametrize("flatten", [flatten_recursive, flatten_iterative])
def test_deep_nesting(flatten: Callable[[list], list]) -> None:
    arr = [1, 2, 3]

    for _ in range(100):
        arr = [arr]

    assert flatten(arr) == [1, 2, 3]
