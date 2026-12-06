from functools import lru_cache
class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        if desiredTotal <= 0:
            return True

        total = maxChoosableInteger * (maxChoosableInteger + 1) // 2

        if total < desiredTotal:
            return False

        @lru_cache(None)
        def dp(remaining, used):
            for num in range(1, maxChoosableInteger + 1):
                bit = 1 << num
                if used & bit == 0:
                    if num >= remaining or not dp(remaining - num, used | bit):
                        return True
            return False

        return dp(desiredTotal, 0)
