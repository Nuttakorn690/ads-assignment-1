from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    if low > high:
        return 0
    first = -((-low) // k)   
    last = high // k         
    if first > last:
        return 0
    count = last - first + 1
    return k * (first + last) * count // 2


def find_balance_point(weights: list[int]) -> int:
    total = sum(weights)
    left = 0
    for i, w in enumerate(weights):
        if left == total - left - w:
            return i
        left += w
    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    pass
