# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(root):
            if not root:
                return 0
            
            left, right = dfs(root.left), dfs(root.right)
            
            return 1 + max(left, right)

        if not root:
            return True
    
        left_subtree = dfs(root.left) if root.left else 0
        right_subtree = dfs(root.right) if root.right else 0

        return abs(left_subtree - right_subtree) <= 1
    