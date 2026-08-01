# MSCS-532 Assignment 6: Medians/Order Statistics and Elementary Data Structures

Two parts: selection algorithms (finding the k-th smallest element) and elementary
data structures implemented from scratch.

## Files

- `selection.py` (Part 1) - Median of Medians (deterministic, worst-case O(n)) and Randomized Quickselect (expected O(n)). Both use three-way partitioning to handle duplicates, and include edge-case tests that check every k.
- `data_structures.py` (Part 2) - Dynamic array (ctypes-backed, doubling growth), matrix, stack (array), queue (circular array), singly linked list (head+tail), and a rooted tree. Each has a self-test.
- `benchmark.py` - Times the two selection algorithms across random, sorted, and reverse-sorted inputs; writes the CSV and figure.

## Requirements

Python 3.9+ and matplotlib (only for `benchmark.py`):

    pip install matplotlib

On macOS with a Homebrew Python: `pip install matplotlib --break-system-packages`

## How to run

    python selection.py         # selection correctness checks
    python data_structures.py   # data structure self-tests
    python benchmark.py         # selection timing comparison (~30-60 s)

`benchmark.py` writes `selection_results.csv` and `selection_timing.png`.

## Summary of findings

**Part 1.** Median of medians reaches O(n) in the worst case by choosing a balanced
pivot (the median of group medians), giving the recurrence T(n) = T(n/5) + T(7n/10)
+ O(n) = O(n). Randomized quickselect reaches O(n) only in expectation, since a bad
run of random pivots can degrade to O(n^2). Both use O(n) extra space here because
the three-way split builds new lists. Empirically both scaled linearly, but median
of medians ran about 3 to 4 times slower than quickselect at 50,000 elements, since
its pivot machinery adds constant-factor work at every level. This is why libraries
generally ship the randomized version.

**Part 2.** Time complexities: dynamic array access O(1), append O(1) amortized,
insert/remove O(n); stack push/pop O(1); queue enqueue/dequeue O(1) amortized;
linked list insert at ends O(1), search/delete O(n), index access O(n); rooted tree
add-child O(1), height/size/traversal O(n). Arrays give fast indexed access and good
cache behavior, so they are the better backing for a stack; linked lists avoid
resizing and give O(1) insertion/deletion at the ends. The right structure depends
on which operations run most often, weighed against memory and cache behavior.
