from typing import List, Dict


def solution(strs: List[str]) -> List[List[str]]:
    memory: Dict[str, List[str]] = {}
    res = []

    for string in strs:
        sorted_string = "".join(sorted(string))

        if sorted_string not in memory:
            memory[sorted_string] = []

        memory[sorted_string].append(string)

    for key in memory:
        res.append(memory[key])

    return res


assert solution([""]) == [[""]]
assert solution(["a"]) == [["a"]]
assert solution(["cat", "tac", "dog", "hop", "oph"]) == [["cat", "tac"], ["dog"], ["hop", "oph"]]
print("OK")
