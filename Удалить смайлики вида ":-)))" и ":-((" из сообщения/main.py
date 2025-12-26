def remove_smileys(s: str) -> str:
    n = len(s)
    i = 0
    out = []

    while i < n:
        # потенциальное начало смайла
        if s[i] == ':' and i + 1 < n and s[i + 1] == '-':
            # есть ли хотя бы одна скобка после ":-"
            if i + 2 < n and s[i + 2] in '()':
                par = s[i + 2]              # либо '(', либо ')'
                j = i + 3
                # проглатываем непрерывный хвост одинаковых скобок
                while j < n and s[j] == par:
                    j += 1
                i = j                        # пропустили смайл целиком
                continue
            else:
                # это не смайл — печатаем текущий символ и идём дальше
                out.append(s[i])
                i += 1
        else:
            out.append(s[i])
            i += 1

    return ''.join(out)


# Примеры
tests = [
    'Я работаю в Гугле :-)))',
    'везет :-) а я туда собеседование завалил :-(( ',
    '(лол:)',
    'Aaaaa!!!!! :-) (()))',
    ':-:-)))(((',
    ':-(', ':-)) text :-(((',
    ':-', ':-x', ':--(', 'text:-)end'
]
for t in tests:
    print(t, '->', remove_smileys(t))