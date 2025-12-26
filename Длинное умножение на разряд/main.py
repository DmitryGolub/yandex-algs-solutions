from typing import List

# 34 * 9 = 306
# 1) 4 * 9 = 36 (6 - пишем 3 - переносим)
# 2) 3 * 9 = 27 + 3 (то что перенесли) = 30 (0 - пишем 3 - переносим)
# 3) 3 записываем

def solution(num1: str, num2: int) -> str:
    carry = 0
    res: List[str] = []

    for i in range(len(num1) - 1, -1, -1):
        total = int(num1[i]) * num2 + carry

        cur_sum = total % 10
        carry = total // 10

        res.append(str(cur_sum))

    if carry: res.append(str(carry))

    return "".join(res[::-1])


assert solution("99", 1) == "99"
assert solution("5", 5) == "25"
assert solution("11", 9) == "99"
assert solution("89", 2) == "178"
assert solution("0", 2) == "0"

print("OK")
