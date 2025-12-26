from math import inf
from typing import List, Tuple


def solution(nums: List[int]) -> Tuple[int]:
    if len(nums) < 3:
        raise ValueError

    first = nums[0]
    min1, min2 = inf, inf # min1 <= min2

    for i in range(1, len(nums)):
        if nums[i] < min1:
            min2, min1 = min1, nums[i]
        elif nums[i] < min2:
            min2 = nums[i]

    return first + min1 + min2

assert solution([1, 2, 3, 12]) == 6
assert solution([5, 4, 3]) == 12
assert solution([10, 3, 1, 1]) == 12
print("OK")
