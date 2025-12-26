from typing import Optional, List


def solution(seats: List[int]) -> int:
    last_one: Optional[int] = None
    res: int = 0

    for i in range(len(seats)):
        if i == len(seats) - 1 and seats[i] == 0:
            res = max(res, i - last_one)

        if seats[i] == 1:
            if last_one is None:
                res = max(res, i)
            else:
                res = max(res, (i - last_one) // 2)

            last_one = id

    return res


assert solution([1, 0, 0, 0, 1, 0, 0, 1]) == 2
assert solution([0, 0, 0, 1, 0, 1]) == 3
assert solution([1, 0, 1, 0, 0, 0]) == 3
assert solution([0, 1]) == 1
assert solution([1, 0]) == 1
assert solution([1]) == 0
print("OK")
