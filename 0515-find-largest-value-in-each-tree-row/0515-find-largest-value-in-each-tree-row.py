from collections import deque

class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        result = []
        queue = deque([root])
        while queue:
            max_value = float('-inf')
            for _ in range(len(queue)):
                node = queue.popleft()
                max_value = max(max_value, node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(max_value)

        return result