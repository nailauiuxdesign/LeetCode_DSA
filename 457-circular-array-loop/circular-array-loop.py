class Solution:
    def circularArrayLoop(self, nums: list[int]) -> bool:
        n = len(nums)

        def next_index(i):
            return (i + nums[i]) % n

        for i in range(n):
            if nums[i] == 0:
                continue

            slow = fast = i
            direction = nums[i] > 0
            while True:
                slow = next_index(slow)
                if (nums[slow] > 0) != direction:
                    break
                fast = next_index(fast)
                if (nums[fast] > 0) != direction:
                    break
                fast = next_index(fast)
                if (nums[fast] > 0) != direction:
                    break
                if slow == fast:
                    if slow == next_index(slow):
                        break
                    return True

            current = i
            while nums[current] != 0 and (nums[current] > 0) == direction:
                next_pos = next_index(current)
                nums[current] = 0
                current = next_pos

        return False