# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        value_lst_l1 = []
        curr = l1
        while curr:
            value_lst_l1.append(str(curr.val))
            curr = curr.next

        value_lst_l2 = []
        curr = l2
        while curr: 
            value_lst_l2.append(str(curr.val))
            curr = curr.next

        total = str(int("".join(value_lst_l1[::-1])) + int("".join(value_lst_l2[::-1])))[::-1]

        res = ListNode()
        curr = res 
        
        for num in total: 
            newnode = ListNode(int(num))
            curr.next = newnode
            curr = curr.next

        return res.next




