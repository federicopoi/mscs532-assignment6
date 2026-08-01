"""
benchmark.py

Empirically compares the two selection algorithms from Part 1, median of medians
and randomized quickselect, by selecting the median of arrays of increasing size
across random, sorted, and reverse-sorted inputs.

Writes:  selection_results.csv, selection_timing.png

Run:  python benchmark.py
"""

import time
import random
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from selection import median_of_medians_select, randomized_quickselect

random.seed(42)

SIZES = [1000, 5000, 10000, 25000, 50000]
KINDS = ["random", "sorted", "reverse"]
TRIALS = 3


def make_data(kind, n):
    if kind == "random":
        return [random.randint(0, n) for _ in range(n)]
    if kind == "sorted":
        return list(range(n))
    if kind == "reverse":
        return list(range(n, 0, -1))
    raise ValueError(kind)


def time_select(fn, data, k):
    best = None
    for _ in range(TRIALS):
        start = time.perf_counter()
        fn(data, k)
        elapsed = time.perf_counter() - start
        if best is None or elapsed < best:
            best = elapsed
    return best


def run():
    rows = []
    print(f"\n{'Distribution':<14}{'n':>8}{'Median of Medians (s)':>24}{'Quickselect (s)':>18}")
    print("-" * 64)
    for kind in KINDS:
        for n in SIZES:
            data = make_data(kind, n)
            k = n // 2                                   # select the median
            t_mom = time_select(median_of_medians_select, data, k)
            t_qs = time_select(randomized_quickselect, data, k)
            rows.append({"distribution": kind, "n": n,
                         "median_of_medians_s": t_mom, "quickselect_s": t_qs})
            print(f"{kind:<14}{n:>8}{t_mom:>24.6f}{t_qs:>18.6f}")
        print("-" * 64)

    with open("selection_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["distribution", "n", "median_of_medians_s", "quickselect_s"])
        w.writeheader(); w.writerows(rows)
    print("Wrote selection_results.csv")

    fig, axes = plt.subplots(1, 3, figsize=(16, 4.2))
    for ax, kind in zip(axes, KINDS):
        xs = [r["n"] for r in rows if r["distribution"] == kind]
        ym = [r["median_of_medians_s"] for r in rows if r["distribution"] == kind]
        yq = [r["quickselect_s"] for r in rows if r["distribution"] == kind]
        ax.plot(xs, ym, marker="s", label="Median of Medians")
        ax.plot(xs, yq, marker="o", label="Randomized Quickselect")
        ax.set_title(f"{kind.capitalize()} input")
        ax.set_xlabel("Input size (n)")
        ax.set_ylabel("Time (seconds)")
        ax.grid(True, alpha=0.3)
        ax.legend()
    fig.suptitle("Deterministic vs Randomized Selection by Input Distribution")
    fig.tight_layout()
    fig.savefig("selection_timing.png", dpi=120)
    print("Saved selection_timing.png")


if __name__ == "__main__":
    run()
    print("\nDone.")
