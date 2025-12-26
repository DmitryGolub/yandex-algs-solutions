def solution(nums: list[int]) -> list:
    left = 0

    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1

    return nums


assert solution([0]) == [0]
assert solution([]) == []
assert solution([1]) == [1]
assert solution([0, 0, 1, 2, 3]) == [1, 2, 3, 0, 0]
assert solution([0, 2, 0]) == [2, 0, 0]
print("OK")
