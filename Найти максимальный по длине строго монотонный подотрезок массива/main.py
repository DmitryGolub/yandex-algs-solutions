def solution(nums: list[int]) -> list[int]:
    # [2, 7, 5, 4, 4, 3]

    if not nums:
        return [-1, -1]

    l = max_len = 0
    res = None

    for r in range(len(nums)):
        if r == len(nums) - 1 or nums[r] <= nums[r+1]:
            if max_len < r - l + 1:
                max_len = r - l + 1
                res = [l, r]
            l = r + 1

    l = 0
    for r in range(len(nums)):
        if r == len(nums) - 1 or nums[r] >= nums[r+1]:
            if max_len < r - l + 1:
                max_len = r - l + 1
                res = [l, r]

            l = r + 1

    return res


assert solution([2, 7, 5, 4, 4, 3]) == [1, 3]
assert solution([7, 5, 4]) == [0, 2]
assert solution([]) == [-1, -1]
assert solution([5]) == [0, 0]
assert solution([5, 7]) == [0, 1]
print("OK")
