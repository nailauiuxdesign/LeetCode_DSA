class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        duplicate = 0

        for num in nums:
            index = abs(num) - 1
            if nums[index] < 0:
                duplicate = abs(num)
            else:
                nums[index] *= -1

        for i, num in enumerate(nums):
            if num > 0:
                return [duplicate, i + 1]