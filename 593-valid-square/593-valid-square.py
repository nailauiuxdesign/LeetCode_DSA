from itertools import combinations
class Solution:
    def validSquare(self, p1: list[int], p2: list[int],
                    p3: list[int], p4: list[int]) -> bool:

        points = [p1, p2, p3, p4]
        distances = set()
        for a, b in combinations(points, 2):
            distance = (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
            distances.add(distance)

        return 0 not in distances and len(distances) == 2
