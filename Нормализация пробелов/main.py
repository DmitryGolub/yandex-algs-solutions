from typing import List


def solution(string: str) -> str:
    res: List[str] = []
    last_symbol_space = False

    for i in range(len(string)):
        if string[i] == " ":
            if not last_symbol_space:
                res.append(string[i])
                last_symbol_space = True
        else:
            res.append(string[i])
            last_symbol_space = False

    return "".join(res)

assert solution("  df ")  == " df "
assert solution("df") == "df"
assert solution("") == ""
assert solution("df            f          t ") == "df f t "
assert solution("   ") == " "
print("OK")
