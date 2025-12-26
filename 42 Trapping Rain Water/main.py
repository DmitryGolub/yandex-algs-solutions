from typing import List


def solution(height: List[int]) -> int:
    res: int = 0
    max_height: int = max(height)

    l, r = 0, len(height) - 1

    prev_height: int = 0
    while height[l] < max_height:
        if height[l] <= prev_height:
            res += prev_height - height[l]
        else:
            prev_height = height[l]
        l += 1

    prev_height: int = 0
    while l <= r:
        if height[r] <= prev_height:
            res += prev_height - height[r]
        else:
            prev_height = height[r]
        r -= 1

    return res
