from typing import List


def solution(nums: List[int]) -> str:
    l = 0
    res: List[str] = []

    nums = sorted(nums)

    for r in range(len(nums)):
        if r == len(nums) - 1 or nums[r] != nums[r+1] - 1:
            if l == r:
                res.append(f"{nums[r]}")
            else:
                res.append(f"{nums[l]}-{nums[r]}")

            l = r + 1

    return ",".join(res)


assert solution([1, 4, 3, 5, 10, 6]) == "1,3-6,10"
assert solution([1, 3, 2]) == "1-3"
assert solution([]) == ""
assert solution([1]) == "1"
print("OK")
