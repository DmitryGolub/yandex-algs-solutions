def solution(string: str) -> str | None:
    if not (string and  isinstance(string, str)):
        raise ValueError("Input can be not empty string")

    res = []
    l = 0

    for r in range(len(string)):
        if not ("A" <= string[r] <= "Z"):
            raise TypeError("Char is not valid")

        if r == len(string) - 1 or string[r] != string[r+1]:
            res.append(string[r])

            if r - l > 0:
                res.append(str(r - l + 1))

            l = r + 1

    return "".join(res)


assert solution("AAAAAABCDDDDDDDDF") == "A6BCD8F"
assert solution("A") == "A"
assert solution("AAAAA") == "A5"

print("OK")