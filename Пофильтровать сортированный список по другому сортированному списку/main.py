from typing import List


def solution(nums1: List[int], nums2: List[int]) -> List[int]:
    i = j = 0
    res: List[int] = []

    while i < len(nums1) and j < len(nums2):
        if nums1[i] < nums2[j]:
            res.append(nums1[i])
            i += 1
        elif nums1[i] > nums2[j]:
            j += 1
        else:
            while i < len(nums1) and nums1[i] == nums2[j]:
                i += 1

    while i < len(nums1):
        res.append(nums1[i])
        i += 1

    return res


assert solution([1, 2, 3, 4], [3, 4]) == [1, 2]
assert solution([], [1, 3, 4]) == []
assert solution([15, 23, 45, 50], [1, 2, 3, 4]) == [15, 23, 45, 50]
assert solution([1, 2, 2, 2, 3, 4, 5], [2]) == [1, 3, 4, 5]
assert solution([1, 1, 1, 1, 1], [1]) == []
assert solution([1, 2, 3, 4, 5], [2, 2, 2, 2]) == [1, 3, 4, 5]
print("OK")
