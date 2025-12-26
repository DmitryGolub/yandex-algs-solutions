def solution(string: str) -> int:
    last_x: int | None = None
    last_y: int | None = None

    last_symbol: str | None = None

    res = len(string)

    for i in range(len(string)):
        if string[i] == "X":
            if last_symbol == "Y":
                diff = i - last_y
                res = min(res, diff)

            last_x = i
            last_symbol = "X"

        elif string[i] == "Y":
            if last_symbol == "X":
                diff = i - last_x
                res = min(res, diff)

            last_y = i
            last_symbol = "Y"

    if last_x is None or last_y is None:
        return 0

    return res


assert solution("XY") == 1
assert solution("XX") == 0
assert solution("YY") == 0
assert solution("") == 0
assert solution("Y") == 0
assert solution("X") == 0
assert solution("XOY") == 2
assert solution("YOX") == 2
assert solution("OXY") == 1
print("OK")
