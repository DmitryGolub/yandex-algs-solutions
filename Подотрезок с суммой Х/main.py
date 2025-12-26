def solution(nums: list[int | None], target: int) -> None | tuple[int, int]:
    if not nums:
        return None

    prefix: dict[int, int] = {0: -1}
    cur_sum = 0

    for i in range(len(nums)):
        cur_sum += nums[i]

        exist = cur_sum - target
        if exist in prefix:
            return prefix[exist] + 1, i

        prefix[cur_sum] = i

    return None


assert solution([10, 1, 3, 4, -2, 0, 3], 5) == (2, 4)
assert solution([-2, -4, 5, -2, 10], -4) == (1, 1)
assert solution([], 100) == None
