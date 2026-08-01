"""
selection.py

MSCS-532 Assignment 6, Part 1.

Two algorithms for the selection problem, finding the k-th smallest element of an
array (k is 1-indexed, so k=1 is the minimum and k=n is the maximum):

  * median_of_medians_select: deterministic, worst-case O(n). It builds a good
    pivot by taking the median of group medians, which guarantees a balanced
    split every time.
  * randomized_quickselect: expected O(n). It picks a pivot at random, which is
    balanced on average but has no worst-case guarantee.

Both use a three-way split (less than / equal to / greater than the pivot), so
arrays with many duplicate elements are handled correctly and efficiently.
"""

import random


def median_of_medians_select(arr, k):
    """Return the k-th smallest element (1-indexed) using the deterministic
    median-of-medians algorithm."""
    if not 1 <= k <= len(arr):
        raise ValueError(f"k={k} out of range for array of length {len(arr)}")
    return _mom_select(list(arr), k - 1)          # work on a copy, 0-indexed


def _mom_select(a, k):                             # k is 0-indexed here
    if len(a) <= 5:
        return sorted(a)[k]
    # median of each group of five
    medians = [sorted(a[i:i + 5])[len(a[i:i + 5]) // 2] for i in range(0, len(a), 5)]
    pivot = _mom_select(medians, len(medians) // 2)  # median of the medians
    lows = [x for x in a if x < pivot]
    equal = [x for x in a if x == pivot]
    highs = [x for x in a if x > pivot]
    if k < len(lows):
        return _mom_select(lows, k)
    if k < len(lows) + len(equal):
        return pivot                               # k falls inside the equal block
    return _mom_select(highs, k - len(lows) - len(equal))


def randomized_quickselect(arr, k):
    """Return the k-th smallest element (1-indexed) using randomized quickselect."""
    if not 1 <= k <= len(arr):
        raise ValueError(f"k={k} out of range for array of length {len(arr)}")
    return _quickselect(list(arr), k - 1)


def _quickselect(a, k):                            # k is 0-indexed here
    if len(a) == 1:
        return a[0]
    pivot = a[random.randint(0, len(a) - 1)]        # pivot chosen uniformly at random
    lows = [x for x in a if x < pivot]
    equal = [x for x in a if x == pivot]
    highs = [x for x in a if x > pivot]
    if k < len(lows):
        return _quickselect(lows, k)
    if k < len(lows) + len(equal):
        return pivot
    return _quickselect(highs, k - len(lows) - len(equal))


if __name__ == "__main__":
    # Correctness: both must match sorted(arr)[k-1] on every case, including
    # duplicates, sorted, and reverse-sorted input.
    cases = {
        "single":          [42],
        "small":           [9, 3, 7, 1, 5],
        "already sorted":  list(range(1, 31)),
        "reverse sorted":  list(range(30, 0, -1)),
        "all identical":   [7] * 25,
        "many duplicates": [random.randint(0, 5) for _ in range(40)],
        "random":          [random.randint(0, 1000) for _ in range(60)],
    }
    print("Selection correctness checks (checking every k):")
    for name, data in cases.items():
        expected = sorted(data)
        ok = True
        for k in range(1, len(data) + 1):
            if median_of_medians_select(data, k) != expected[k - 1]:
                ok = False
            if randomized_quickselect(data, k) != expected[k - 1]:
                ok = False
        print(f"  {name:<16} {'PASS' if ok else 'FAIL'}")
