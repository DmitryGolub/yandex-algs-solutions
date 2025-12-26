from typing import List, Tuple

Point = Tuple[int, int]  # (time, value)

def sum_series(a: List[Point], b: List[Point]) -> List[Point]:
    """
    Складывает два ступенчатых графика, заданных точками (time, value).
    Величина между точками постоянна, до первой точки равна 0.
    Возвращает минимальное представление суммы (без повторов и слиянием точек с одинаковым time).
    Время O(len(a)+len(b)), память O(1) сверх ответа.
    """
    i = j = 0
    a_val = b_val = 0
    res: List[Point] = []
    last_sum = None

    def push(time: int, cur_sum: int):
        nonlocal last_sum
        if last_sum != cur_sum:          # пишем только когда сумма реально изменилась
            if res and res[-1][0] == time:
                res[-1] = (time, cur_sum)  # объединить точки с одинаковым временем
            else:
                res.append((time, cur_sum))
            last_sum = cur_sum

    while i < len(a) or j < len(b):
        # выберем следующий момент времени
        if j == len(b) or (i < len(a) and a[i][0] < b[j][0]):
            t, a_val = a[i]
            i += 1
            push(t, a_val + b_val)
        elif i == len(a) or (j < len(b) and b[j][0] < a[i][0]):
            t, b_val = b[j]
            j += 1
            push(t, a_val + b_val)
        else:  # a[i].time == b[j].time
            t = a[i][0]
            a_val = a[i][1]
            b_val = b[j][1]
            i += 1
            j += 1
            push(t, a_val + b_val)

    return res