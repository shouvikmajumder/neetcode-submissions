"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        node_to_copy = {None:None}

        curr = head
        while curr: 
            node_copy = Node(curr.val)
            node_to_copy[curr] = node_copy
            curr = curr.next

        curr = head 
        while curr:
            #now we need to link our nodes properly
            node_copy = node_to_copy[curr]

            random_orig = curr.random
            next_orig = curr.next

            next_orig_copy = node_to_copy[next_orig]
            random_orig_copy = node_to_copy[random_orig]

            node_copy.next = next_orig_copy
            node_copy.random = random_orig_copy

            curr = curr.next

        return node_to_copy[head]


