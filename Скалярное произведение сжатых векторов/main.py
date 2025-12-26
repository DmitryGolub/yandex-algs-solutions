from typing import Iterable, List, Tuple

Pair = Tuple[int, int]  # (value, count)

def dot_product_packed(a: List[Pair], b: List[Pair]) -> int:
    """
    Скалярное произведение двух векторов одинаковой длины,
    заданных в виде [(value, count), ...].

    Пример:
        dot_product_packed([(1, 3)], [(1, 2), (10, 1)]) == 12
    """
    i = j = 0                  # индексы по спискам пар
    rem_a = rem_b = 0          # сколько элементов текущего блока осталось «неиспользованными»
    val_a = val_b = 0          # значения текущих блоков
    res = 0

    while True:
        # подгружаем следующий блок из A при необходимости
        if rem_a == 0:
            while i < len(a) and a[i][1] == 0:
                i += 1  # пропустить нули счётчиков
            if i == len(a):
                break
            val_a, rem_a = a[i]
            i += 1

        # подгружаем следующий блок из B при необходимости
        if rem_b == 0:
            while j < len(b) and b[j][1] == 0:
                j += 1
            if j == len(b):
                break
            val_b, rem_b = b[j]
            j += 1

        # берём минимум из оставшихся
        take = rem_a if rem_a < rem_b else rem_b
        res += val_a * val_b * take
        rem_a -= take
        rem_b -= take

    # оба вектора должны быть полностью израсходованы
    if rem_a != 0 or rem_b != 0 or any(c for _, c in a[i:]) or any(c for _, c in b[j:]):
        raise ValueError("vectors have different total lengths")

    return res


# Примеры
assert dot_product_packed([(1, 3)], [(1, 2), (10, 1)]) == 12
assert dot_product_packed([(4, 2), (5, 1)], [(7, 3)]) == 4*7*2 + 5*7*1
assert dot_product_packed([], []) == 0