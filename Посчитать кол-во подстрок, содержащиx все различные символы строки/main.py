def solution(s: str) -> int:
    l = 0
    all_unique = len(set(s))
    count_unique = 0
    memory = {}

    for r in range(len(s)):
        if s[r] not in memory:
            count_unique += 1

        memory[s[r]] = memory.get(s[r], 0) + 1




assert(solution("abca")) == 3
assert(solution("aa")) == 3
assert(solution("ffg")) == 2