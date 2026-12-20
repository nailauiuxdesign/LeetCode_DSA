import random
from itertools import accumulate
from bisect import bisect_right

class Solution:
    def __init__(self, rects: list[list[int]]):
        self.rects = rects
        self.areas = []
        for x1, y1, x2, y2 in rects:
            area = (x2 - x1 + 1) * (y2 - y1 + 1)
            self.areas.append(area)
        self.areas = list(accumulate(self.areas))

    def pick(self) -> list[int]:
        target = random.randint(0, self.areas[-1] - 1)
        index = bisect_right(self.areas, target)
        x1, y1, x2, y2 = self.rects[index]
        x = random.randint(x1, x2)
        y = random.randint(y1, y2)
        return [x, y]
