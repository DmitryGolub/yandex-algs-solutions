def solution(intervals: list[tuple[int, int]]) -> int:
    if not intervals:
        return 0

    memory = []

    for interval in intervals:
        memory.append((interval[0], 1))
        memory.append((interval[1], -1))

    memory.sort()

    res = 0
    cur_sum = 0
    for _, action in memory:
        cur_sum += action
        res = max(res, cur_sum)

    return res


assert solution([(1, 10), (4, 5), (5, 10)]) == 2
assert solution([(1, 10), (4, 6), (5, 10)]) == 3
assert solution([]) == 0
assert solution([(1, 1)]) == 0
assert solution([(1, 2)]) == 1

print("OK")