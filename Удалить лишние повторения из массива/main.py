from typing import List, Dict


def solution(nums: List[int], k: int) -> List[int]:
    res: List[int] = []
    memory: Dict[int, int] = {}

    for i in range(len(nums)):
        if memory.get(nums[i], 0) < k:
            res.append(nums[i])
            memory[nums[i]] = memory.get(nums[i], 0) + 1

    return res

assert solution([1, 1, 1, 1, 2, 2, 2, 2, 4, 4, 4, 4, 5, 6, 6, 7], 2) == [1, 1, 2, 2, 4, 4, 5, 6, 6, 7]
assert solution([], 100) == []
assert solution([1, 1, 1, 1], 100) == [1, 1, 1, 1]
assert solution([1, 1, 1, 4, 5, 2], 0) == []

print("OK")
