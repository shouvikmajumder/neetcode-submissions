# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        node_lst = []
        reordered_node_lst = []
        curr = head
        
        while curr:
            node_lst.append(curr)
            curr = curr.next
        
        left,right = 0, len(node_lst) -1 

        while left <= right: 
            reordered_node_lst.append(node_lst[left])
            reordered_node_lst.append(node_lst[right])
            left +=1 
            right -= 1

        if not reordered_node_lst: 
            return []
        else: 
                
            new_lst_head = reordered_node_lst[0]
            curr = new_lst_head

            for idx in range(1, len(reordered_node_lst)):
                newnode = reordered_node_lst[idx]
                curr.next = newnode
                curr = curr.next
            curr.next = None




            






