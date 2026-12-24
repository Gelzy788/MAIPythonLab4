def flatten_recursive(arr: list) -> list:
    """Flattens a nested list recursively.

    Args:
        arr (list): The nested list to flatten.

    Returns:
        list: The flattened list.

    Raises:
        TypeError: If arr is not a list.
    """
    if not isinstance(arr, list):
        raise TypeError("Expected a list")

    formatted_list = []

    for i in arr:
        if isinstance(i, list):
            formatted_list.extend(flatten_recursive(i))
        else:
            formatted_list.append(i)

    return formatted_list


def flatten_iterative(arr: list) -> list:
    """Flattens a nested list iteratively.

    Args:
        arr (list): The nested list to flatten.

    Returns:
        list: The flattened list.

    Raises:
        TypeError: If arr is not a list.
    """
    if not isinstance(arr, list):
        raise TypeError("Expected a list")

    formatted_list = []
    stack = arr[::-1]

    while stack:
        current = stack.pop()

        if isinstance(current, list):
            stack.extend(current[::-1])
        else:
            formatted_list.append(current)

    return formatted_list