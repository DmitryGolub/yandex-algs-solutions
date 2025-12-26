from typing import Tuple, List


def solution(intervals: List[Tuple[int, int]]) -> int:
    events = []

    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))

    events.sort(key=lambda x: (x[0], x[1]))

    max_rooms = 0
    current_rooms = 0

    for time, change in events:
        current_rooms += change
        max_rooms = max(max_rooms, current_rooms)

    return max_rooms


assert solution([(1, 10), (4, 5), (5, 10)]) == 2
assert solution([(1, 10), (4, 6), (5, 10)]) == 3
assert solution([]) == 0
assert solution([(1, 1)]) == 0
assert solution([(1, 2)]) == 1

print("OK")
