class Solution:
    def maxCount(self, m: int, n: int, ops: list[list[int]]) -> int:
        min_rows = m
        min_cols = n
        for rows, cols in ops:
            min_rows = min(min_rows, rows)
            min_cols = min(min_cols, cols)
        return min_rows * min_cols