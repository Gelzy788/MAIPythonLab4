def insertion_sort(arr: list) -> list:
    """ Sorts a list using the insertion sort algorithm

    Args:
        arr (list): The list to be sorted

    Returns:
        list: The sorted list
    
    Raises:
    TypeError: If arr is not a list or its elements
        cannot be compared
    """
    
    if not isinstance(arr, list):
            raise TypeError("Expected a list")
    
    res = arr.copy()
    
    for i in range(1, len(res)):
        key = res[i]
        j = i - 1
        
        while j >= 0 and res[j] > key:
            res[j + 1] = res[j]
            j -= 1

        res[j + 1] = key

    return res

def quick_sort(arr: list) -> list:
    """ Sorts a list using the quick sort algorithm

    Args:
        arr (list): The list to be sorted

    Returns:
        list: The sorted list
    
    Raises:
    TypeError: If arr is not a list or its elements
        cannot be compared
    """
    
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    
    if len(arr) <= 1:
        return arr.copy()
        
    pivot = arr[len(arr) // 2]
    less = []
    more = []
    equal = []
    res = []
    
    for num in arr:
        if num < pivot:
            less.append(num)
        elif num > pivot:
            more.append(num)
        else:
            equal.append(num)
    
    res.extend(quick_sort(less))
    res.extend(equal)
    res.extend(quick_sort(more))
    
    return res