# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        prev_left = dummy
        for _ in range(0, left - 1):
            prev_left = prev_left.next
        left_node = prev_left.next

        right_node = left_node
        for _ in range(left, right):
            right_node = right_node.next
        after_right = right_node.next

        prev, curr = prev_left, left_node
        while curr is not after_right:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        prev_left.next = prev
        left_node.next = curr

        return dummy.next