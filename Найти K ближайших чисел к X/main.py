from typing import List


def solution(nums: List[int], k: int, x: int) -> List[int]:
    l, r = 0, len(nums) - k

    while l < r:
        m = (r + l) // 2

        if abs(nums[m] - x) > abs(nums[m + k] - x):
            l = m + 1
        else:
            r = m

    return nums[l:l+k]

assert solution([1, 2, 3, 4, 5], 2, 3) == [2, 3]
assert solution([1, 2, 3, 4, 5], 2, 10) == [4, 5]
assert solution([1, 1, 1, 1, 1], 3, -1) == [1, 1, 1]
assert solution([2], 1, 1) == [2]
print("OK")
