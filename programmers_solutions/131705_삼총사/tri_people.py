from itertools import combinations
from typing import List

def is_zero_sum(a: int, b: int, c: int) -> bool:
    return a + b + c == 0


def solution(number: List[int]) -> int:
    return sum(is_zero_sum(a, b, c)for a, b, c in combinations(number, 3))