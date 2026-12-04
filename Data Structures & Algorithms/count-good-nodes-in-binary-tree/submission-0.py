# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def search(node, curr_max):
            nonlocal count
            if not node:
                return
            if node.val >= curr_max:
                count += 1
            new_max = max(curr_max, node.val)
            if node.left:
                search(node.left, new_max)
            if node.right:
                search(node.right, new_max)
        search(root, float("-inf"))
        return count