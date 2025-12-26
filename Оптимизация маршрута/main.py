from typing import List, Set, Tuple


def solution(directions: List[str]) -> List[str]:
    memory: Set[Tuple[int, int]] = {(0, 0)}
    coords: List[Tuple[int, int]] = [(0, 0)]
    result: List[str] = []

    x, y = 0, 0

    for direction in directions:
        if direction == "L":
            nx, ny = x - 1, y
        elif direction == "U":
            nx, ny = x, y + 1
        elif direction == "R":
            nx, ny = x + 1, y
        elif direction == "D":
            nx, ny = x, y - 1
        else:
            continue

        new_coord: Tuple[int, int] = (nx, ny)

        if new_coord in memory:
            while coords and coords[-1] != new_coord:
                memory.remove(coords.pop())
                result.pop()
        else:
            memory.add(new_coord)
            coords.append(new_coord)
            result.append(direction)
        x, y = new_coord

    return result


assert solution(["L", "U", "L"]) == ["L", "U", "L"]
assert solution(["R", "L", "U"]) == ["U"]
assert solution(["R"]) == ["R"]
assert solution(["L", "D", "R", "U", "L"]) == ["L"]
assert solution(["L", "L", "L", "D", "L", "D", "R", "R", "R", "U", "U", "U"]) == ["L", "U"]
assert solution([]) == []

print("OK")
