"""
Assignment 6
Part 1: Medians and Order Statistics

This file implements two selection algorithms:

1) Deterministic linear time selection
   (Median of Medians based selection)

2) Randomized expected linear time selection
   (Quickselect with random pivot)

Both functions expose a 1 based interface for k:
    select_deterministic(arr, k)
    select_randomized(arr, k)

k = 1 returns the smallest element
k = len(arr) returns the largest element
"""

from __future__ import annotations
from typing import List, Any
import random


# ------------- Helper functions shared by both algorithms -------------


def _partition_three_way(arr: List[Any], pivot: Any):
    """
    Partition arr into three new lists:
        less:    elements smaller than pivot
        equal:   elements equal to pivot
        greater: elements larger than pivot
    This design works correctly when there are duplicates.
    """
    less = []
    equal = []
    greater = []

    for x in arr:
        if x < pivot:
            less.append(x)
        elif x > pivot:
            greater.append(x)
        else:
            equal.append(x)

    return less, equal, greater


# ------------- Deterministic selection: Median of Medians -------------


def _insertion_sort(arr: List[Any]) -> None:
    """
    Simple insertion sort, used only on very small arrays
    (groups of size at most five), so this is efficient enough.
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def _median_of_group(group: List[Any]) -> Any:
    """
    Sort a small group and return its median element.
    Group size is at most five.
    """
    _insertion_sort(group)
    middle = len(group) // 2
    return group[middle]


def _choose_pivot_deterministic(arr: List[Any]) -> Any:
    """
    Choose a pivot using the Median of Medians idea.

    Steps:
    1) Split arr into groups of at most five elements
    2) Find the median of each group
    3) Recursively find the median of these medians
    """
    n = len(arr)
    if n <= 5:
        # For small arrays, simply take the median directly
        return _median_of_group(arr[:])

    medians = []
    for i in range(0, n, 5):
        group = arr[i:i + 5]
        medians.append(_median_of_group(group))

    # Recursively select the median of the medians list
    # We want the middle element in the medians list
    middle_index = len(medians) // 2
    return _deterministic_select_internal(medians, middle_index)


def _deterministic_select_internal(arr: List[Any], k_index: int) -> Any:
    """
    Internal version of deterministic selection.

    arr: list of values
    k_index: zero based index of the order statistic to find
             0   -> smallest
             n-1 -> largest
    """
    if len(arr) == 1:
        # Only one element, must be the answer
        return arr[0]

    # Choose pivot using Median of Medians
    pivot = _choose_pivot_deterministic(arr)

    # Partition into three groups
    less, equal, greater = _partition_three_way(arr, pivot)

    if k_index < len(less):
        # Desired element is in the "less" part
        return _deterministic_select_internal(less, k_index)
    elif k_index < len(less) + len(equal):
        # Desired element is equal to the pivot
        return pivot
    else:
        # Desired element is in the "greater" part
        new_index = k_index - len(less) - len(equal)
        return _deterministic_select_internal(greater, new_index)


def select_deterministic(arr: List[Any], k: int) -> Any:
    """
    Public interface for deterministic selection.

    Parameters:
        arr: list of comparable elements
        k:   1 based index of the order statistic to find
             k = 1        returns the smallest element
             k = len(arr) returns the largest element

    Returns:
        The k-th smallest element in arr.

    Raises:
        ValueError if k is out of range.
    """
    if not 1 <= k <= len(arr):
        raise ValueError("k is out of range")

    # Work on a shallow copy so that the original array is not modified
    arr_copy = list(arr)
    k_index = k - 1      # convert to zero based index
    return _deterministic_select_internal(arr_copy, k_index)


# ------------- Randomized selection: Quickselect -------------


def _randomized_select_internal(arr: List[Any], k_index: int) -> Any:
    """
    Internal version of randomized selection using Quickselect.

    arr: list of values
    k_index: zero based index of the order statistic
    """
    if len(arr) == 1:
        return arr[0]

    # Choose a random pivot from the array
    pivot = random.choice(arr)

    # Partition around the pivot
    less, equal, greater = _partition_three_way(arr, pivot)

    if k_index < len(less):
        return _randomized_select_internal(less, k_index)
    elif k_index < len(less) + len(equal):
        return pivot
    else:
        new_index = k_index - len(less) - len(equal)
        return _randomized_select_internal(greater, new_index)


def select_randomized(arr: List[Any], k: int) -> Any:
    """
    Public interface for randomized selection.

    Parameters:
        arr: list of comparable elements
        k:   1 based index of the order statistic to find

    Returns:
        The k-th smallest element in arr.

    This algorithm runs in expected O(n) time.
    """
    if not 1 <= k <= len(arr):
        raise ValueError("k is out of range")

    arr_copy = list(arr)
    k_index = k - 1
    return _randomized_select_internal(arr_copy, k_index)


# ------------- Simple self test -------------


def _self_test() -> None:
    """
    Run some simple tests to check correctness of both algorithms.
    This is not a formal test suite, just a basic sanity check.
    """
    print("Running self test for selection algorithms")

    test_cases = [
        [3, 1, 4, 1, 5, 9, 2],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
        [5, 5, 5, 5, 5],
        [1],
        [7, 3, 3, 3, 9, 1, 2, 8],
    ]

    for arr in test_cases:
        print(f"\nArray: {arr}")
        sorted_arr = sorted(arr)
        n = len(arr)

        for k in range(1, n + 1):
            expected = sorted_arr[k - 1]
            det_result = select_deterministic(arr, k)
            rand_result = select_randomized(arr, k)
            print(f"k = {k}: expected {expected}, "
                  f"deterministic {det_result}, "
                  f"randomized {rand_result}")
            assert det_result == expected
            assert rand_result == expected

    print("\nSelf test passed. Both algorithms appear correct.")


if __name__ == "__main__":
    _self_test()
