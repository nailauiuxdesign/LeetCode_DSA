class BSTIterator:
    def __init__(self, root, reverse=False):
        self.stack = []
        self.reverse = reverse
        self.push_nodes(root)

    def push_nodes(self, node):
        while node:
            self.stack.append(node)
            if self.reverse:
                node = node.right
            else:
                node = node.left

    def next(self):
        node = self.stack.pop()
        if self.reverse:
            self.push_nodes(node.left)
        else:
            self.push_nodes(node.right)
        return node.val


class Solution:
    def findTarget(self, root: TreeNode | None, k: int) -> bool:
        if not root:
            return False

        left = BSTIterator(root)
        right = BSTIterator(root, True)
        low = left.next()
        high = right.next()
        while low < high:
            total = low + high
            if total == k:
                return True
            elif total < k:
                low = left.next()
            else:
                high = right.next()

        return False