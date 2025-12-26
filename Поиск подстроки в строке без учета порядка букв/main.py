from typing import Dict


def solution(s: str, t: str) -> int:
    if len(s) > len(t):
        return -1

    if len(t) == 0:
        return 0

    memory: Dict[str, int] = {}

    for i in range(len(s)):
        memory[s[i]] = memory.get(s[i], 0) + 1

    for i in range(len(t)):
        memory[t[i]] = memory.get(t[i], 0) - 1
        if memory[t[i]] == 0: del memory[t[i]]

        j = i - len(s)
        if j >= 0:
            memory[t[j]] = memory.get(t[j], 0) + 1
            if memory[t[j]] == 0: del memory[t[j]]

        if not memory:
            return j + 1

    return -1


assert solution("ab", "dddddabffff") == 5
assert solution("abc", "abc") == 0
assert solution("", "") == 0
print("OK")
