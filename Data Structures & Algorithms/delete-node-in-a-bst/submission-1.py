class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        parent = None
        curr = root

        while curr and curr.val != key:
            parent = curr
            curr = curr.left if key < curr.val else curr.right

        if not curr:
            return root  

  
        replacement = self._remove(curr)

        if not parent:
            return replacement
        if parent.left == curr:
            parent.left = replacement
        else:
            parent.right = replacement

        return root

    def _remove(self, node: TreeNode) -> Optional[TreeNode]:
        if not node.left:
            return node.right
        if not node.right:
            return node.left

        succ_parent = node
        succ = node.right
        while succ.left:
            succ_parent = succ
            succ = succ.left

        if succ_parent != node:
            succ_parent.left = succ.right
            succ.right = node.right

        succ.left = node.left
        return succ