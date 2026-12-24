
from __future__ import annotations

from typing import Any


def fast_power_mod(base: int, exp: int, mod: int) -> int:
    """Compute (base ** exp) % mod using recursive repeated squaring."""

    if exp == 0:
        return 1 % mod

    half = fast_power_mod(base, exp // 2, mod)

    result = (half * half) % mod

    if exp % 2 == 1:
        result = (result * base) % mod

    return result


def total_file_size(node: dict[str, Any], ext: str | None = None) -> int:
    """Compute total disk usage using multiple recursion."""

    if node["type"] == "file":
        if ext is None or node["name"].endswith(ext):
            return node["size"]
        return 0

    if ext is not None:
        return sum(
            total_file_size(child, ext)
            for child in node.get("children", [])
        )

    total = node["size"]

    for child in node.get("children", []):
        total += total_file_size(child, ext)

    return total


def find_first_at_least(sorted_data: list[int], target: int) -> int:
    """Find the first index whose value is >= target using iteration."""

    low = 0
    high = len(sorted_data)

    while low < high:
        mid = (low + high) // 2

        if sorted_data[mid] < target:
            low = mid + 1
        else:
            high = mid

    return low
