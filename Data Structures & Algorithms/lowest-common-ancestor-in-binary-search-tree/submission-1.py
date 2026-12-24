# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def dfs(node, path, target): # prolly use this twice on p and q
            if not node:
                return
            path.append(node)
            if node == target:
                return path     
            if dfs(node.left, path, target) or dfs(node.right, path, target):
                return True
            path.pop()




            
        p_path = []
        dfs(root, p_path, p)
        q_path = []
        dfs(root, q_path, q)
        print(p_path)
        print(q_path)

        common = [x for x in p_path if x in q_path]
        print(common)
        common_ancestor = common.pop()
        return common_ancestor


            

                    
            
                    
