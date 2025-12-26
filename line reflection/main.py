def solution(points: list[list[int]]) -> bool:
    if not points:
        return True

    memory: dict[tuple[int, int], int] = {}
    mn = mx = points[0][0]

    for x, y in points:
        mx = max(mx, x)
        mn = min(mn, x)

        memory[(x, y)] = memory.get((x, y), 0) + 1

    # line = (mx + mn) / 2 # = 4
    # x = 2
    # new_x = 2 * line - x # 6

    s = mx + mn

    for x, y in points:
        exist = (s - x, y)
        if exist in memory:
            memory[exist] -= 1
            if memory[exist] == 0: del memory[exist]

    return not memory


assert solution([[0, 0]]) == True
assert solution([]) == True
assert solution([[0, 0], [10, 0]]) == True
assert solution([[10, 0], [10, 0]]) == True
assert solution([[0, 0], [0, 0], [10, 0]]) == False
assert solution([[0, 0], [1, 1]]) == False
assert solution([[0, 0], [1, 0], [3, 0]]) == False
assert solution([[0, 0], [0, 1], [1, 1], [2, 2], [3, 1], [4, 1], [4, 0]]) == True

print("OK")