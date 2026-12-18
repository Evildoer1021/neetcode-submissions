# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #reversed list
        dummy = ListNode(0, head)
        fast = slow = dummy
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        print(length)
        for i in range(length - n):
            slow = slow.next
            fast = fast.next
        fast = fast.next.next
        slow.next = fast
        return dummy.next


