from typing import List

# 2 3 5 7 11
#   l      r
#
# index = 3
# k = 2


def solution(nums: List[int], index: int, k: int) -> list[int]:
    l, r = index-1, index
    res: List[int] = []

    if not (0 <= index <= len(nums) - 1):
        return []

    if k >= len(nums):
        return nums

    while r - l <= k:
        if r >= len(nums):
            res.append(nums[l])
            l -= 1
        elif l < 0:
            res.append(nums[r])
            r += 1
        elif abs(nums[index] - nums[l]) <= abs(nums[index] - nums[r]):
            res.append(nums[l])
            l -= 1
        else:
            res.append(nums[r])
            r += 1

    return res


assert solution([2, 3, 5, 7, 11], 3, 2) == [7, 5]
assert solution([4, 12, 15, 15, 24], 1, 3) == [12, 15, 15]
assert solution([2, 3, 5, 7, 11], 2, 2) == [5, 3]
assert solution([2], 0, 1) == [2]
assert solution([2, 3], 0, 1) == [2]
assert solution([1, 2], 23, 1) == []
print("OK")
