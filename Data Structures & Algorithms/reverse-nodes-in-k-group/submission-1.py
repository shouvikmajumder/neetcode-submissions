# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        #gather nodes in a list 
        #split the list in groups of noes length k
        # revese them if the len(sublst) == k otherwise dont revese them 

        node_lst = []
        curr = head

        while curr:
            node_lst.append(curr)
            curr = curr.next
        
        node_groups = []

        left, right = 0, k
        while right <= len(node_lst) -1:

            node_groups.append(node_lst[left:right])

            left = right
            right += k if right + k <= len(node_lst)-1 else len(node_lst)-1
        
        node_groups.append(node_lst[left:])

        for groups in node_groups: 
            if len(groups) == k: 
                groups.reverse()
        
        res = ListNode()

        curr = res

        for node_group in node_groups: 
            for node in node_group: 
                curr.next = node 
                curr = curr.next 

        curr.next = None

        return res.next





        
        

        
        

