# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        stack = [root]

        while stack:
            node = stack.pop()
            
            if abs(self.get_height(node.left) - self.get_height(node.right)) > 1:
                return False
            
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return True
        
    def get_height(self, root):
        if not root:
            return 0
        left , right = self.get_height(root.left), self.get_height(root.right)

        return 1 + max(left,right)    
    
        

