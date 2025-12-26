def reverse_words_keep_spaces(s: str) -> str:
    """Меняет порядок слов на обратный, не двигая сами пробелы.
    Слово — непрерывная последовательность НЕ-пробельных символов.
    """
    if not s:
        return s
    
    # 1) Собираем слова вручную
    words = []
    i, n = 0, len(s)
    while i < n:
        if s[i] == ' ':
            i += 1
            continue
        
        j = i
        while j < n and s[j] != ' ':
            j += 1
        words.append(s[i:j])
        i = j
    
    # 2) Объединяем слова в обратном порядке в одну строку
    reversed_text = ""
    for w in range(len(words) - 1, -1, -1):
        reversed_text += words[w]
    
    # 3) Заполняем результат: пробел остается, иначе берем следующий символ
    res = []
    text_idx = 0
    for ch in s:
        if ch == ' ':
            res.append(' ')
        else:
            res.append(reversed_text[text_idx])
            text_idx += 1
    
    return ''.join(res)


ex = "__hello_my__dear__world_".replace('_', ' ')
ans = reverse_words_keep_spaces(ex)
print(ans.replace(' ', '_'))  # -> "__world_dear__my__hello_"

assert reverse_words_keep_spaces("") == ""
assert reverse_words_keep_spaces("     ") == "     "
assert reverse_words_keep_spaces("abc") == "abc"
assert reverse_words_keep_spaces("  a  bc d ") == "  d  bc a "