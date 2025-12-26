def solution(string: str) -> bool:
    if not string:
        return False

    deleted = False

    l, r = 0, len(string) - 1

    while l <= r:
        if string[l] != string[r]:
            if deleted:
                return False

            if string[l+1] == string[r]:
                l += 1
                deleted = True
            elif string[l] == string[r-1]:
                r -= 1
                deleted = True
            else:
                return False

        l += 1
        r -= 1

    return True


tests = [
    ("aba", True),
    ("abca", True),
    ("ab", True),
    ("a", True),
    ("aaa", True),
    ("aaaa", True),
    ("abba", True),
    ("", False),
    ("ababbabac", True),
    ("xyc", False),
    ("test", True),
]

for test in tests:
    print(f"TEST {test}")
    assert solution(test[0]) == test[1]

print("OK")
