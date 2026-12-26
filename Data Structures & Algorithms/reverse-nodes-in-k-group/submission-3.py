# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        # first node in the dummy list
        group_prev = dummy
        
        while True:
            # find the kth (last) node in this group
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            
            # the first node in the next group
            group_next = kth.next

            # reverse the first k nodes and the first node in the current group will be linked to the first node in the next group after reversing
            prev, curr = group_next, group_prev.next
            while curr is not group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            
            # the prev node in the old group will point to the first node in the reversed group, and update the group_prev
            old_first = group_prev.next
            group_prev.next = kth
            group_prev = old_first