# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        D = 0
        def pre_order(node, D):
            if not node:
                print("fah")
                return D
            print("D value: ", D)
            print(node.val)
            left_result = pre_order(node.left, D + 1)
            right_result = pre_order(node.right, D + 1)
            if left_result > right_result:
                return left_result
            else:
                return right_result
        return pre_order(root, D)
