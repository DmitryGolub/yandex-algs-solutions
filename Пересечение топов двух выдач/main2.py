# С учетом повторений
from typing import List, Optional, Dict

# 1 2 3 4
# 2 0 1 3
# 0 1 2 3

# 1 1 1 2
# 1 3 1 4


def solution(arr1: List[int], arr2: List[int]) -> List[int]:
    memory1: Dict[int, int] = {}
    memory2: Dict[int, int] = {}
    count: int = 0
    res: List[Optional[int]] = []

    for i in range(len(arr1)):
        elem1 = arr1[i]
        elem2 = arr2[i]

        if memory1.get(elem1, 0) < memory2.get(elem1, 0):
            count += 1
        memory1[elem1] = memory1.get(elem1, 0) + 1

        if memory2.get(elem2, 0) < memory1.get(elem2, 0):
            count += 1
        memory2[elem2] = memory2.get(elem2, 0) + 1

        res.append(count)

    return res


assert solution([1, 2, 3, 4], [2, 0, 1, 3]) == [0, 1, 2, 3]
assert solution([1, 2, 3, 4], [1, 2, 3, 4]) == [1, 2, 3, 4]
assert solution([1, 2, 3, 4], [0, 0, 0, 0]) == [0, 0, 0, 0]
assert solution([4, 3, 2, 1], [1, 2, 3, 4]) == [0, 0, 2, 4]
assert solution([1, 1, 1, 2], [1, 3, 1, 4]) == [1, 1, 2, 2]
print("OK")
