from typing import *


def merge(intervals: List[List[int]]) -> List[List[int]]:
    intervals.sort()

    if not intervals:
        return intervals

    start, end = intervals[0]
    res = []

    for i, interval in enumerate(intervals):
        cur_start, cur_end = interval

        if cur_start > end:
            res.append([start, end])
            start, end = cur_start, cur_end
        else:
            end = max(end, cur_end)

        if i == len(intervals) - 1:
            res.append([start, end])

    return res