from typing import List, Tuple


def solution(nums: List[int]) -> Tuple[int, int] | None:
    if len(nums) < 2:
        return None

    if nums[1] > nums[0]:
        mx1, mx2 = nums[1], nums[0]
    else:
        mx1, mx2 = nums[0], nums[1]

    for i in range(1, len(nums)):
        if nums[i] > mx1:
            mx1, mx2 = nums[i], mx1
        elif nums[i] > mx2:
            mx2 = nums[i]

    return mx1, mx2


assert solution([1, 5, 3, 9, 7]) == (9, 7)
assert solution([10, 10, 5]) == (10, 10)
assert solution([2, 1]) == (2, 1)
assert solution([1]) is None
print("OK")
