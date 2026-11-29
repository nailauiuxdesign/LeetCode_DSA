class Solution:
    def findRelativeRanks(self, nums: list[int]) -> list[str]:
        sorted_nums = sorted(nums, reverse=True)
        ranks = {}
        for i, score in enumerate(sorted_nums):
            if i == 0:
                ranks[score] = "Gold Medal"
            elif i == 1:
                ranks[score] = "Silver Medal"
            elif i == 2:
                ranks[score] = "Bronze Medal"
            else:
                ranks[score] = str(i + 1)
        return [ranks[score] for score in nums]
