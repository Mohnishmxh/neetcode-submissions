class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        
        def dfs(node: TreeNode | None):
            if not node:
                return
            dfs(node.left)         
            dfs(node.right)         
            result.append(node.val) 
            
        dfs(root)
        return result