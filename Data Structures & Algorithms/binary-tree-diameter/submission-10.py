# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        res = 0

        def dfs(root): 
            nonlocal res

            if not root:
                return 0
            left,right = self.get_height(root.left), self.get_height(root.right)     
            diameter = left + right
            res = max(res, diameter)

            return dfs(root.left) or dfs(root.right)

        dfs(root)

        return res 


    def get_height(self,root):
        if not root:
            return 0
        left, right = self.get_height(root.left) , self.get_height(root.right)

        return 1 + max(left,right)




