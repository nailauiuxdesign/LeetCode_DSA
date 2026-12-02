from collections import Counter

class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        count = Counter()

        def dfs(node):
            if not node:
                return 0
            total = node.val + dfs(node.left) + dfs(node.right)
            count[total] += 1
            return total
            
        dfs(root)
        max_freq = max(count.values())
        return [total for total, freq in count.items() if freq == max_freq]