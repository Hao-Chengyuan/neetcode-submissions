# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        greater = ListNode()
        smaller = ListNode()
        curr = head
        g = greater
        s = smaller

        while curr is not None:
            
            if curr.val >= x:
                g.next = ListNode(val=curr.val)
                g = g.next

            else:
                s.next = ListNode(val=curr.val)
                s = s.next
            
            curr = curr.next

        g.next = None
        s.next = greater.next

        return smaller.next           