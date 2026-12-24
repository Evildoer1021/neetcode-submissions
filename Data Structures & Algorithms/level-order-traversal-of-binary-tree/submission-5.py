# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        nested_list = []
        
        def level_order_traversal(node):
            nonlocal nested_list
            q = deque()
            q.append(node)
            
            while q:
                nested = []
                for _ in range(len(q)):
                    node = q.popleft()
                    nested.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                nested_list.append(nested)
                
                
               

        
        level_order_traversal(root)
        return nested_list
                    
                    