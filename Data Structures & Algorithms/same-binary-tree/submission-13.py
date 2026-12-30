from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # do bfs at the same time 
        if not p and not q:
            return True
        
        queue = deque([(p,q)])

        while queue:
            q_Node, p_Node = queue.popleft()

            if p_Node and not q_Node or q_Node and not p_Node:
                return False
            if q_Node.val != p_Node.val:
                return False 
            
            if q_Node.left or p_Node.left:
                queue.append((q_Node.left,p_Node.left))

            if q_Node.right or p_Node.right:
                queue.append((q_Node.right,p_Node.right))

        return True        
                