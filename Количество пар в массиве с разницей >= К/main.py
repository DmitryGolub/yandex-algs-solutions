from typing import List


def solution(nums: List[int], k: int) -> int:
    count = l = 0

    nums = sorted(nums)

    for r in range(len(nums)):
        # l < r - нужны пары из чисел с разными индексами
        # l <= r число с самим собой может образовать пару
        while l <= r and nums[r] - nums[l] >= k:
            count += len(nums) - r
            l += 1

    return count


assert solution([1, 1, 2, 4], 1) == 5
assert solution([1, 1, 1, 1], 0) == 10
assert solution([1, 2, 3, 4], 20) == 0
assert solution([], 2) == 0
assert solution([1], 0) == 1
assert solution([1, 1, 2, 4], 0) == 10

print("OK")
