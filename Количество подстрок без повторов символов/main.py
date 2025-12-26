def solution(string: str) -> int:
    l = res = 0

    memory: set[str] = set()

    for r in range(len(string)):
        while string[r] in memory:
            memory.remove(string[l])
            l += 1

        res += r - l + 1
        memory.add(string[l])

    return res

# abcbac

assert solution("aba") == 5
assert solution("") == 0
assert solution("aa") == 2
assert solution("a") == 1
assert solution("ab") == 3
print("OK")
