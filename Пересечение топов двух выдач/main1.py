# Без учета повторений
from typing import List, Set, Optional

# 1 2 3 4
# 2 0 1 3
# 0 1 2 3

def solution(arr1: List[int], arr2: List[int]) -> List[int]:
    set1: Set[int] = set()
    set2: Set[int] = set()
    count: int = 0
    res: List[Optional[int]] = []

    for i in range(len(arr1)):
        elem1 = arr1[i]
        elem2 = arr2[i]

        if elem1 in set2 and elem1 not in set1:
            count += 1
        set1.add(elem1)

        if elem2 in set1 and elem2 not in set2:
            count += 1
        set2.add(elem2)

        res.append(count)

    return res

assert solution([1, 2, 3, 4], [2, 0, 1, 3]) == [0, 1, 2, 3]
assert solution([1, 2, 3, 4], [1, 2, 3, 4]) == [1, 2, 3, 4]
assert solution([1, 2, 3, 4], [0, 0, 0, 0]) == [0, 0, 0, 0]
assert solution([4, 3, 2, 1], [1, 2, 3, 4]) == [0, 0, 2, 4]
print("OK")
