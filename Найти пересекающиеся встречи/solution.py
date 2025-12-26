from dataclasses import dataclass
from typing import List, Set

@dataclass(frozen=True)
class Meeting:
    start: int
    end: int

    def is_crossing(self, other: Meeting) -> bool:
        return not (other.start >= self.end or other.end <= self.start)

def crossing(meetings: List[Meeting]) -> List[Meeting]:
    res: Set[Meeting] = set()
    n = len(meetings)
    for i in range(n):
        for j in range(i + 1, n):
            m1, m2 = meetings[i], meetings[j]
            if m1.is_crossing(m2):
                res.add(m1)
                res.add(m2)
    return list(res)


if __name__ == "__main__":
    meetings = [
        Meeting(1, 5),
        Meeting(2, 6),
        Meeting(7, 10),
        Meeting(8, 12),
    ]
    print(crossing(meetings))
