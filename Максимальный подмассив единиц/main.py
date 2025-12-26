from typing import List


def solution(nums: List[int]) -> int:
    l = count_zero = res = 0

    for r in range(len(nums)):
        if nums[r] == 0:
            count_zero += 1

        while count_zero > 1:
            if nums[l] == 0:
                count_zero -= 1
            l += 1

        res = max(res, r - l)

    return res

assert solution([0, 0]) == 0
assert solution([1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1]) == 5
assert solution([1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1]) == 6
assert solution([1, 0]) == 1
assert solution([0, 1]) == 1
assert solution([1, 1]) == 1
print("OK")

