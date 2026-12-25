# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        number_of_paths = 0
        def dfs(root, max_in_path):
    
            nonlocal number_of_paths
     
            if not root:
                return 0
            if root.val >= max_in_path:
                max_in_path = root.val
                number_of_paths += 1

            dfs(root.left, max_in_path)
            dfs(root.right, max_in_path)
        
            
            
            
        dfs(root, root.val)
        return number_of_paths