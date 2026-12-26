import re
import math

class Solution:
    def fractionAddition(self, expression: str) -> str:
        numbers = list(map(int, re.findall(r'[+-]?\d+', expression)))
        numerator = 0
        denominator = 1

        for i in range(0, len(numbers), 2):
            num = numbers[i]
            den = numbers[i + 1]
            numerator = numerator * den + num * denominator
            denominator *= den
            gcd = math.gcd(numerator, denominator)
            numerator //= gcd
            denominator //= gcd

        return f"{numerator}/{denominator}"