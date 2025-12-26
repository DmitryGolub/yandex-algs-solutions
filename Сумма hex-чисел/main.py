# fed
# 13
# 1000

def solution(num1: str, num2: str) -> str:
    p1 = len(num1) - 1
    p2 = len(num2) - 1
    carry = 0
    res = []

    while p1 >= 0 and p2 >= 0:
        total = int(num1[p1], 16) + int(num2[p2], 16) + carry

        cur_sum = total % 16
        carry = total // 16

        res.append(hex(cur_sum)[2:])

        p1 -= 1
        p2 -= 1

    while p1 >= 0:
        total = int(num1[p1], 16) + carry

        cur_sum = total % 16
        carry = total // 16

        res.append(hex(cur_sum)[2:])

        p1 -= 1

    while p2 >= 0:
        total = int(num2[p2], 16) + carry

        cur_sum = total % 16
        carry = total // 16

        res.append(hex(cur_sum)[2:])

        p2 -= 1

    if carry:
        res.append(hex(carry)[2:])

    return "".join(res[::-1]).lower()


assert solution("fed", "13") == "1000"
assert solution("fff", "1") == "1000"
assert solution("ff", "ff") == "1fe"
print("OK")
