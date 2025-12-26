def fuzzysearch(needle: str, haystack: str, *, case_sensitive: bool = False) -> bool:
    """
    True, если `needle` встречается в `haystack` как подпоследовательность
    (символы идут в том же порядке, но не обязательно подряд).

    Параметры:
      case_sensitive — учитывать регистр (по умолчанию нет).

    Сложность: O(len(haystack)), один проход.
    """
    if not case_sensitive:
        needle, haystack = needle.lower(), haystack.lower()

    # Пустая строка всегда «находится»
    if needle == "":
        return True
    if len(needle) > len(haystack):
        return False

    i = 0  # индекс в needle
    for ch in haystack:      # один проход по haystack
        if ch == needle[i]:
            i += 1
            if i == len(needle):
                return True
    return False