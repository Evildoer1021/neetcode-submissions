# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        right_view = []
        
        def level_order_traversal(node):
            nested_list = []
            q = deque()
            q.append(node)
            
            while q:
                nested = []
                for _ in range(len(q)):
                    node = q.popleft()
                    nested.append(node)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                nested_list.append(nested)
            return nested_list
                
        order = level_order_traversal(root)
        
            
        i = 0
        while root:
            right_view.append(root.val)
            for level in reversed(order[i]):
                if level.right != None:
                    root = level.right
                    print(root.val)
                    i += 1
                    break
                elif level.left != None:
                    root = level.left
                    print(root.val)
                    i += 1
                    break
                root = None
            
        return right_view
                

        