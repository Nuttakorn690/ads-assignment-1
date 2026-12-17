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
    max_end = None
    for start, end in sorted(slots):
        if max_end is not None and start < max_end:
            return True
        max_end = end if max_end is None else max(max_end, end)
    return False