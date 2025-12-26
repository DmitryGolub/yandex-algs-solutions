def solution(string1: str, string2: str) -> bool:
    edits = 0

    len1, len2 = len(string1), len(string2) # len(string1) > len(string2)

    if len1 < len2:
        len1, string1, len2, string2 = len2, string2, len1, string1

    if len1 - len2 > 1:
        return False

    p1, p2 = 0, 0

    while p1 < len1 and p2 < len2:
        if string1[p1] != string2[p2]:
            edits += 1
            if edits > 1:
                return False
            elif len1 == len2:
                p1 += 1
                p2 += 1
            else:
                p1 += 1
        else:
            p1 += 1
            p2 += 1

    if p1 < len1 or p2 < len2:
        edits += 1

    return edits <= 1
