import heapq
from collections import defaultdict
class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        small = []  # Max heap (negative values)
        large = []  # Min heap
        delayed = defaultdict(int)
        small_size = 0
        large_size = 0
        result = []

        def remove_top(heap, sign):
            while heap and delayed[sign * heap[0]] > 0:
                num = sign * heapq.heappop(heap)
                delayed[num] -= 1

        def balance():
            nonlocal small_size, large_size
            if small_size > large_size + 1:
                heapq.heappush(large, -heapq.heappop(small))
                small_size -= 1
                large_size += 1
                remove_top(small, -1)
            elif small_size < large_size:
                heapq.heappush(small, -heapq.heappop(large))
                large_size -= 1
                small_size += 1
                remove_top(large, 1)

        for i, num in enumerate(nums):
            if not small or num <= -small[0]:
                heapq.heappush(small, -num)
                small_size += 1
            else:
                heapq.heappush(large, num)
                large_size += 1
            balance()

            if i >= k:
                old = nums[i - k]
                delayed[old] += 1
                if old <= -small[0]:
                    small_size -= 1
                    if old == -small[0]:
                        remove_top(small, -1)
                else:
                    large_size -= 1
                    if large and old == large[0]:
                        remove_top(large, 1)
                balance()

            if i >= k - 1:
                if k % 2:
                    result.append(float(-small[0]))
                else:
                    result.append((-small[0] + large[0]) / 2)

        return result