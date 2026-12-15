class Solution:
    def magicalString(self, n: int) -> int:
        if n == 0:
            return 0

        s = [1, 2, 2]
        index = 2
        next_num = 1

        while len(s) < n:
            count = s[index]
            s.extend([next_num] * count)
            next_num = 3 - next_num
            index += 1

        return s[:n].count(1)